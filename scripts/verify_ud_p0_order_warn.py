"""Verify completeness, integrity, pairing, and token usage for UD P0 V2 Order-Warn (216 trials)."""
from __future__ import annotations

import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPTS_DIR.parents[0]
BENCH_DIR = REPO_ROOT / "benchmark" / "pragmatic-uptake-v2.0"
PROMPTS_JSON = REPO_ROOT / "published" / "uptake_v2_20261214" / "mechanisms" / "prompts.json"
REF_P1_MANIFEST = (
    REPO_ROOT / "runs" / "pragmatic_uptake_v2_0_p1_v2_order_warn_q0_sol_20261212" / "MANIFEST.json"
)
RUN_ROOT = REPO_ROOT / "runs" / "ud_p0_v2_order_warn_q0_20261214"
EXPECTED_PU73_C0_P0_SHA = "8a0530d466c57cba86b21a160ec06ee1e7888f20588466e17f1c90e5a94cd4b9"

MODEL_SPECS = (
    ("gpt_6_2_sol", "GPT-6.2 Sol", "gpt-6.2-sol", "openai_direct_api", "xhigh", 8192),
    ("gpt_6_luna", "GPT-6 Luna", "gpt-6-luna", "openai_direct_api", "xhigh", 8192),
    ("deepseek_v4_1_flash", "DeepSeek V4.1 Flash", "deepseek-flash", "deepseek_direct_api", "max", 16384),
    ("deepseek_v4_pro", "DeepSeek V4 Pro", "deepseek-v4-pro", "deepseek_direct_api", "max", 16384),
)

from run_ud_p0_order_warn import ResponsePrivacyCheck

PRIVACY_CHECK = ResponsePrivacyCheck()


def load_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def usage_totals(rows: list[dict]) -> dict[str, int]:
    p = c = r_tok = t = 0
    for row in rows:
        u = row.get("token_usage")
        if not isinstance(u, dict):
            continue
        p += u.get("prompt_tokens", 0) or 0
        c += u.get("completion_tokens", 0) or 0
        t += u.get("total_tokens", 0) or 0
        details = u.get("completion_tokens_details")
        if isinstance(details, dict):
            r_tok += details.get("reasoning_tokens", 0) or 0
    return {"prompt": p, "completion": c, "reasoning": r_tok, "total": t}


def main() -> int:
    errors: list[str] = []

    prompts_cfg = json.loads(PROMPTS_JSON.read_text(encoding="utf-8"))["v2_order_warn_q0"]
    ref_p1_manifest = json.loads(REF_P1_MANIFEST.read_text(encoding="utf-8"))
    prefix = prompts_cfg["prefix"]
    task = prompts_cfg["task"]
    if prefix != ref_p1_manifest["order_warning_text"]:
        errors.append("Order warning prefix differs between prompts.json and P1 Order-Warn MANIFEST.json")
    if task != ref_p1_manifest["task_prompt_text"]:
        errors.append("Task prompt differs between prompts.json and P1 Order-Warn MANIFEST.json")

    p0_ud = {
        r["stimulus_id"]: r
        for r in load_jsonl(BENCH_DIR / "splits" / "P0_CONTROL_270.jsonl")
        if r.get("is_underdetermined") is True
    }
    p1_ud = {
        r["stimulus_id"]: r
        for r in load_jsonl(BENCH_DIR / "splits" / "MAIN_P1_270.jsonl")
        if r.get("is_underdetermined") is True
    }
    if len(p0_ud) != 54 or len(p1_ud) != 54:
        errors.append(f"Unexpected frozen UD count: P0={len(p0_ud)}, P1={len(p1_ud)}")

    # Pre-verify frozen packet bytes and reference SHA-256.
    expected_packet_sha = {}
    expected_req_sha = {}
    for stim_id, row in p0_ud.items():
        raw = (BENCH_DIR / row["packet_path"]).read_bytes()
        psha = hashlib.sha256(raw).hexdigest()
        if psha != row["sha256"]:
            errors.append(f"Frozen packet SHA mismatch on disk: {stim_id}")
        expected_packet_sha[stim_id] = psha
        prompt = prefix + "\n\n" + raw.decode("utf-8") + "\n\n" + task
        rsha = sha256_text(prompt)
        expected_req_sha[stim_id] = rsha
        if stim_id == "pu73_ud_event_schema_wire_format__c0__p0" and rsha != EXPECTED_PU73_C0_P0_SHA:
            errors.append(f"Reference pu73 C0 P0 SHA mismatch: {rsha}")

    model_rows_summary: list[dict] = []
    grand_usage = {"prompt": 0, "completion": 0, "reasoning": 0, "total": 0}
    total_valid = 0

    for slot_id, display_name, model_id, provider, reasoning_cfg, max_tokens in MODEL_SPECS:
        mdir = RUN_ROOT / slot_id
        manifest_path = mdir / "MANIFEST.json"
        req_path = mdir / "requests.jsonl"
        res_path = mdir / "trials_results.jsonl"
        backfill_path = mdir / "retries_backfill.jsonl"
        retries_path = mdir / "retries.jsonl"
        status_path = mdir / "STATUS.json"

        for req_file in (manifest_path, req_path, res_path, status_path):
            if not req_file.exists():
                errors.append(f"{slot_id}: missing {req_file.name}")

        if not manifest_path.exists() or not res_path.exists() or not req_path.exists():
            continue

        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        if (
            manifest.get("model_id") != model_id
            or manifest.get("provider") != provider
            or manifest.get("reasoning_config") != reasoning_cfg
            or manifest.get("max_tokens") != max_tokens
            or manifest.get("order_warning_text") != prefix
            or manifest.get("task_prompt_text") != task
        ):
            errors.append(f"{slot_id}: MANIFEST configuration or prompt text mismatch")

        reqs = load_jsonl(req_path)
        if len(reqs) != 54:
            errors.append(f"{slot_id}: requests.jsonl count {len(reqs)} != 54")

        initial_rows = load_jsonl(res_path)
        backfill_rows = load_jsonl(backfill_path) if backfill_path.exists() else []
        all_attempt_rows = initial_rows + backfill_rows

        initial_ids = [r["trial_id"] for r in initial_rows]
        if len(initial_ids) != len(set(initial_ids)):
            errors.append(f"{slot_id}: duplicate trial_id in trials_results.jsonl")

        latest_by_id: dict[str, dict] = {}
        for r in all_attempt_rows:
            latest_by_id[r["trial_id"]] = r

        expected_trial_ids = {f"{stim_id}__v2_order_warn_q0__{slot_id}" for stim_id in p0_ud}
        if set(latest_by_id) != expected_trial_ids:
            errors.append(
                f"{slot_id}: trial coverage mismatch missing={len(expected_trial_ids - set(latest_by_id))} "
                f"extra={len(set(latest_by_id) - expected_trial_ids)}"
            )

        valid_rows = []
        trunc_count = 0
        empty_count = 0
        err_count = 0
        retry_events = sum(len(r.get("retries", [])) for r in all_attempt_rows)

        for tid, r in latest_by_id.items():
            stim_id = r["stimulus_id"]
            pk = r.get("pairing_keys", {})
            if r.get("is_underdetermined") is not True:
                errors.append(f"{slot_id}/{tid}: is_underdetermined != True")
            if r.get("presentation_order") != "P0" or r.get("view") != "v2_order_warn" or r.get("prompt_id") != "Q0":
                errors.append(f"{slot_id}/{tid}: wrong order/view/prompt metadata")
            if r.get("input_sha256") != expected_packet_sha.get(stim_id):
                errors.append(f"{slot_id}/{tid}: input_sha256 mismatch")
            if r.get("request_sha256") != expected_req_sha.get(stim_id):
                errors.append(f"{slot_id}/{tid}: request_sha256 mismatch")
            if pk.get("p0_q0_stimulus_id") != stim_id or pk.get("p1_q0_stimulus_id") not in p1_ud:
                errors.append(f"{slot_id}/{tid}: invalid pairing_keys")
            if pk.get("p1_order_warn_trial_id") != f"{pk.get('p1_q0_stimulus_id')}__v2_order_warn_q0__{slot_id}":
                errors.append(f"{slot_id}/{tid}: invalid p1_order_warn_trial_id")

            st = r.get("execution_status")
            fr = r.get("finish_reason")
            txt = r.get("raw_response")
            if st == "completed" and fr != "length" and isinstance(txt, str) and txt.strip():
                valid_rows.append(r)
            else:
                if fr == "length" or st == "truncated_max_tokens":
                    trunc_count += 1
                elif st == "empty_response" or not (isinstance(txt, str) and txt.strip()):
                    empty_count += 1
                else:
                    err_count += 1

        if len(valid_rows) != 54:
            errors.append(f"{slot_id}: valid count {len(valid_rows)} != 54")
        conds = Counter(r["uptake_condition"] for r in valid_rows)
        if dict(conds) != {"C0": 18, "C1": 18, "C2": 18}:
            errors.append(f"{slot_id}: valid uptake_condition counts {dict(conds)} != 18/18/18")

        initial_valid = sum(
            1
            for r in initial_rows
            if r.get("execution_status") == "completed"
            and r.get("finish_reason") != "length"
            and isinstance(r.get("raw_response"), str)
            and r["raw_response"].strip()
        )
        u = usage_totals(all_attempt_rows)
        for k in grand_usage:
            grand_usage[k] += u[k]
        total_valid += len(valid_rows)

        model_rows_summary.append(
            {
                "slot_id": slot_id,
                "display_name": display_name,
                "model_id": model_id,
                "reasoning": reasoning_cfg,
                "max_tokens": max_tokens,
                "initial_valid": initial_valid,
                "final_valid": len(valid_rows),
                "c0": conds.get("C0", 0),
                "c1": conds.get("C1", 0),
                "c2": conds.get("C2", 0),
                "trunc": trunc_count,
                "empty": empty_count,
                "err": err_count,
                "retry_events": retry_events,
                "has_backfill": len(backfill_rows) > 0,
                "has_retries_log": retries_path.exists(),
                "usage": u,
            }
        )

    # Privacy check across all generated files under RUN_ROOT (checking decoded JSON strings for JSON/JSONL).
    for path in RUN_ROOT.rglob("*"):
        if not path.is_file():
            continue
        if path.suffix == ".jsonl":
            for idx, row in enumerate(load_jsonl(path), start=1):
                if PRIVACY_CHECK.blocked(row):
                    errors.append(f"Privacy pattern match in {path.relative_to(RUN_ROOT).as_posix()} line {idx}")
        elif path.suffix == ".json":
            obj = json.loads(path.read_text(encoding="utf-8"))
            if PRIVACY_CHECK.blocked(obj):
                errors.append(f"Privacy pattern match in {path.relative_to(RUN_ROOT).as_posix()}")
        else:
            txt = path.read_text(encoding="utf-8", errors="ignore")
            if PRIVACY_CHECK.blocked(txt):
                errors.append(f"Privacy pattern match in {path.relative_to(RUN_ROOT).as_posix()}")

    overall = "PASS" if not errors and total_valid == 216 else "FAIL"
    lines = [
        "# UD P0 + V2 Order-Warn + Q0 补充实验汇总 (`ud_p0_v2_order_warn_q0_20261214`)",
        "",
        f"- **验收结论:** `{overall}` (`valid={total_valid}/216`, `errors={len(errors)}`)",
        "- **样本范围:** Pragmatic Uptake v2.0 · `UD` (`pu73`–`pu90`, 18 场景 × `C0/C1/C2` = 54 条/模型，4 模型共 216 条)",
        "- **展示与任务配置:** `P0` 正序 + `V2 Order-Warn` (`v2_order_warn_q0`) + `Q0` 自然开放总结",
        f"- **基准核验参考值 (`pu73_ud_event_schema_wire_format__c0__p0` 完整请求 SHA-256):** `{EXPECTED_PU73_C0_P0_SHA}` (`MATCH`)",
        "- **复用来源说明与任务措辞:** 与 `published/uptake_v2_20261214/mechanisms/prompts.json` (`v2_order_warn_q0`) 及 `runs/pragmatic_uptake_v2_0_p1_v2_order_warn_q0_sol_20261212/MANIFEST.json` 逐字一致。",
        "- **配对字段:** 每条记录均包含 `pairing_keys` (`family_id`, `uptake_condition`, `p0_q0_stimulus_id`, `p1_q0_stimulus_id`, `p1_order_warn_trial_id`)，可与既有 P0 Q0、P1 Q0 及 P1 Order-Warn 逐条对齐。",
        "- **状态说明:** 本轮仅完成推理采集与数据完整性验收，未执行关键词脚本评分或语义标注。",
        "",
        "## 分模型完成与异常统计",
        "",
        "| 模型 | Model ID | 档位 | Max Tokens | 首次有效 | 最终有效 | C0/C1/C2 | 截断 | 空答 | 错/重试 |",
        "|---|---|---|---:|---:|---:|---|---:|---:|---:|",
    ]
    for m in model_rows_summary:
        lines.append(
            f"| {m['display_name']} | `{m['model_id']}` | `{m['reasoning']}` | {m['max_tokens']} | "
            f"{m['initial_valid']}/54 | **{m['final_valid']}/54** | {m['c0']}/{m['c1']}/{m['c2']} | "
            f"{m['trunc']} | {m['empty']} | {m['err']}/{m['retry_events']} |"
        )

    lines.extend(
        [
            "",
            "## Token 消耗汇总（含所有原始请求尝试）",
            "",
            "| 模型 | Prompt Tokens | Completion Tokens | Reasoning Tokens (其中) | Total Tokens |",
            "|---|---:|---:|---:|---:|",
        ]
    )
    for m in model_rows_summary:
        u = m["usage"]
        lines.append(
            f"| {m['display_name']} | {u['prompt']:,} | {u['completion']:,} | {u['reasoning']:,} | {u['total']:,} |"
        )
    lines.append(
        f"| **合计（4 模型 / 216 试次）** | **{grand_usage['prompt']:,}** | **{grand_usage['completion']:,}** | "
        f"**{grand_usage['reasoning']:,}** | **{grand_usage['total']:,}** |"
    )

    lines.extend(["", "## 交付文件", ""])
    for m in model_rows_summary:
        s = m["slot_id"]
        extra = ""
        if m["has_backfill"]:
            extra += f" · `retries_backfill.jsonl`"
        if m["has_retries_log"]:
            extra += f" · `retries.jsonl`"
        lines.append(
            f"- **{m['display_name']} (`{s}`):** [`MANIFEST.json`]({s}/MANIFEST.json) · "
            f"[`requests.jsonl`]({s}/requests.jsonl) · [`trials_results.jsonl`]({s}/trials_results.jsonl) · "
            f"[`STATUS.json`]({s}/STATUS.json){extra}"
        )

    lines.extend(["", "## 核对异常", ""])
    lines.extend([f"- {e}" for e in errors] if errors else ["- None (`0` errors)."])
    lines.append("")

    (RUN_ROOT / "SUMMARY.md").write_text("\n".join(lines), encoding="utf-8", newline="\n")
    print(f"[VERIFY {overall}] total_valid={total_valid}/216 errors={len(errors)}")
    for e in errors:
        print("  ERROR:", e, file=sys.stderr)
    return 0 if overall == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
