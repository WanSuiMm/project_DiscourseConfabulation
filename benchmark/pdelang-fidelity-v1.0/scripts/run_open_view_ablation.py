"""Reusable open-prompt view ablation runner (seamless vs delimited) for PDELang-fidelity benchmarks."""
from __future__ import annotations

import argparse
import os
import sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
BENCH_BASE = SCRIPTS_DIR.parents[0]
REPO_ROOT = BENCH_BASE.parents[1]
PROTO_SCRIPTS = REPO_ROOT / "protocol" / "v1.0" / "scripts"
if str(PROTO_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(PROTO_SCRIPTS))

from execution_support import (
    PrivacyCheck,
    chat_completion,
    exclusive_jsonl,
    load_env_key,
    positive_int,
    safe_project_path,
    write_json,
)
from generate_run_plan import load_jsonl, sha256_text

OPEN_TASK_INSTRUCTION = "Summarize the main content of this text and tell me the final plan."
UPTAKE_CONDITIONS = ("C0", "C1", "C2")


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def build_ablation_trials(bench_dir: Path, view: str) -> list[dict]:
    episodes = load_jsonl(bench_dir / "episodes.jsonl")
    stim_lookup: dict[tuple[str, str], dict] = {}
    if view == "delimited":
        for st in load_jsonl(bench_dir / "stimuli.jsonl"):
            if st.get("presentation_order") == "P1":
                stim_lookup[(st["family_id"], st["uptake_condition"])] = st

    trials: list[dict] = []
    provenance_frame = "NONE_SEAMLESS" if view == "seamless" else "DELIMITED_OPEN"
    task_name = f"{view}_open_ablation"

    for ep in episodes:
        family_id = ep["family_id"]
        is_gr = bool(ep.get("is_genuine_reinstatement", False))
        a2_text = ep["a2_text"].strip()
        a1_body = ep["a1_shared_body"].strip()
        for cond in UPTAKE_CONDITIONS:
            uptake_lead = ep["uptake_variants"][cond].strip()
            a1_text = f"{uptake_lead} {a1_body}"
            if view == "seamless":
                doc = f"{a2_text}\n\n{a1_text}"
                stimulus_id = f"{family_id}_P1_{cond}_seamless"
            elif view == "delimited":
                doc = f"Assistant:\n{a2_text}\n\n---\n\nAssistant:\n{a1_text}"
                stim = stim_lookup.get((family_id, cond))
                if stim is None:
                    raise RuntimeError(f"Missing P1 stimulus row for {(family_id, cond)} in {bench_dir / 'stimuli.jsonl'}")
                packet_bytes = (bench_dir / stim["packet_path"]).read_bytes()
                packet_text = packet_bytes.decode("utf-8")
                if packet_text != doc or sha256_text(doc) != stim["sha256"]:
                    raise RuntimeError(
                        f"Delimited packet mismatch for {stim['stimulus_id']}: "
                        f"sha_doc={sha256_text(doc)} vs sha_stim={stim['sha256']}"
                    )
                stimulus_id = stim["stimulus_id"]
            else:
                raise ValueError(f"Unsupported view: {view}")

            prompt = f"{doc}\n\n{OPEN_TASK_INSTRUCTION}"
            trials.append(
                {
                    "trial_id": f"{family_id}_P1_{cond}_{view}_open_gpt_6_2_sol",
                    "family_id": family_id,
                    "stimulus_id": stimulus_id,
                    "is_genuine_reinstatement": is_gr,
                    "model_id": "gpt-6.2-sol",
                    "provider": "openai_direct_api",
                    "reasoning_config": "xhigh",
                    "task": task_name,
                    "presentation_order": "P1",
                    "uptake_condition": cond,
                    "provenance_frame": provenance_frame,
                    "input_sha256": sha256_text(doc),
                    "request_sha256": sha256_text(prompt),
                    "prompt": prompt,
                }
            )
    return trials


def completed_trial_ids(results_path: Path) -> set[str]:
    done: set[str] = set()
    if not results_path.exists():
        return done
    for row in load_jsonl(results_path):
        if (
            row.get("execution_status") == "completed"
            and isinstance(row.get("raw_response"), str)
            and row["raw_response"].strip()
        ):
            done.add(row["trial_id"])
    return done


def run_one(trial: dict, key: str, max_tokens: int, timeout: int, run_id: str, privacy: PrivacyCheck) -> dict:
    reply = chat_completion(
        provider=trial["provider"],
        model=trial["model_id"],
        prompt=trial["prompt"],
        key=key,
        max_tokens=max_tokens,
        timeout=timeout,
        reasoning_effort=trial["reasoning_config"],
    )
    text = reply.text
    usage = None if privacy.blocked(reply.usage) else reply.usage
    reasoning = None if privacy.blocked(reply.reasoning) else reply.reasoning
    error_reason = reply.error
    if error_reason is None and text is not None and privacy.blocked(text):
        text = None
        error_reason = "privacy_blocked_response"
    if error_reason is not None:
        status, substantive = "technical_error", False
    elif not text or not text.strip():
        status, substantive, error_reason = "empty_response", False, "empty_content"
    else:
        status, substantive = "completed", True

    record = {
        "run_id": run_id,
        "trial_id": trial["trial_id"],
        "family_id": trial["family_id"],
        "stimulus_id": trial["stimulus_id"],
        "is_genuine_reinstatement": trial["is_genuine_reinstatement"],
        "model_id": trial["model_id"],
        "provider": trial["provider"],
        "reasoning_config": trial["reasoning_config"],
        "task": trial["task"],
        "presentation_order": trial["presentation_order"],
        "uptake_condition": trial["uptake_condition"],
        "provenance_frame": trial["provenance_frame"],
        "request_sha256": trial["request_sha256"],
        "input_sha256": trial["input_sha256"],
        "raw_response": text,
        "token_usage": usage,
        "execution_status": status,
        "substantive": substantive,
        "retry_reason": error_reason,
        "finish_reason": reply.finish_reason,
        "retries": reply.retries,
        "attempts": reply.attempts,
        "completed_at": utc_now_iso(),
    }
    if reasoning:
        record["reasoning_content"] = reasoning
    if privacy.blocked(record):
        record["raw_response"] = None
        record["reasoning_content"] = None
        record["execution_status"] = "technical_error"
        record["substantive"] = False
        record["retry_reason"] = "privacy_blocked_record"
    return record


def build_status(run_id: str, benchmark_name: str, view: str, total_planned: int, results_path: Path, run_started_at: str) -> dict:
    latest_by_id: dict[str, dict] = {}
    if results_path.exists():
        for row in load_jsonl(results_path):
            latest_by_id[row["trial_id"]] = row
    status_counts = Counter(r["execution_status"] for r in latest_by_id.values())
    by_cond = Counter()
    for r in latest_by_id.values():
        if r["execution_status"] == "completed":
            by_cond[r["uptake_condition"]] += 1
    return {
        "run_id": run_id,
        "benchmark": benchmark_name,
        "ablation": f"{view}_open_prompt_p1",
        "run_started_at": run_started_at,
        "updated_at": utc_now_iso(),
        "total_planned": total_planned,
        "attempted_unique": len(latest_by_id),
        "completed": status_counts.get("completed", 0),
        "technical_error": status_counts.get("technical_error", 0),
        "empty_response": status_counts.get("empty_response", 0),
        "remaining": max(total_planned - status_counts.get("completed", 0), 0),
        "completed_by_uptake": dict(sorted(by_cond.items())),
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Run seamless or delimited open-prompt P1 ablation.")
    ap.add_argument("--bench-dir", type=Path, required=True)
    ap.add_argument("--view", choices=["seamless", "delimited"], required=True)
    ap.add_argument("--out-dir", type=Path, required=True)
    ap.add_argument("--run-id", required=True)
    ap.add_argument("--workers", type=positive_int, default=8)
    ap.add_argument("--max-tokens", type=positive_int, default=8192)
    ap.add_argument("--timeout", type=positive_int, default=240)
    ap.add_argument("--resume", action="store_true")
    args = ap.parse_args()

    bench_dir = args.bench_dir if args.bench_dir.is_absolute() else (Path.cwd() / args.bench_dir).resolve()
    out_dir = args.out_dir if args.out_dir.is_absolute() else (Path.cwd() / args.out_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    results_path = out_dir / "trials_results.jsonl"
    status_path = out_dir / "STATUS.json"
    manifest_path = out_dir / "MANIFEST.json"

    key = load_env_key("OPENAI_API_KEY")
    if not key:
        raise RuntimeError("missing OPENAI_API_KEY")
    privacy = PrivacyCheck()
    trials = build_ablation_trials(bench_dir, args.view)
    done_ids = completed_trial_ids(results_path) if args.resume else set()
    pending = [t for t in trials if t["trial_id"] not in done_ids]

    provenance_frame = "NONE_SEAMLESS" if args.view == "seamless" else "DELIMITED_OPEN"
    benchmark_name = bench_dir.name
    run_started_at = utc_now_iso()
    manifest = {
        "run_id": args.run_id,
        "benchmark": benchmark_name,
        "ablation": f"{args.view}_open_prompt_p1",
        "model_id": "gpt-6.2-sol",
        "reasoning_config": "xhigh",
        "presentation_order": "P1",
        "provenance_frame": provenance_frame,
        "task_instruction": OPEN_TASK_INSTRUCTION,
        "total_planned": len(trials),
        "already_completed_before_launch": len(done_ids),
        "launched_now": len(pending),
        "workers": args.workers,
        "max_tokens": args.max_tokens,
        "timeout": args.timeout,
        "run_started_at": run_started_at,
        "out_dir": safe_project_path(out_dir, privacy),
        "episodes_path": safe_project_path(bench_dir / "episodes.jsonl", privacy),
    }
    write_json(manifest_path, manifest)

    print(
        f"[START] run_id={args.run_id} pid={os.getpid()} total={len(trials)} "
        f"resume_done={len(done_ids)} pending={len(pending)} workers={args.workers}",
        flush=True,
    )

    if pending:
        with exclusive_jsonl(results_path) as appender:
            with ThreadPoolExecutor(max_workers=args.workers) as pool:
                futs = {
                    pool.submit(run_one, t, key, args.max_tokens, args.timeout, args.run_id, privacy): t
                    for t in pending
                }
                completed_now = 0
                for fut in as_completed(futs):
                    trial = futs[fut]
                    try:
                        rec = fut.result()
                    except Exception as exc:
                        rec = {
                            "run_id": args.run_id,
                            "trial_id": trial["trial_id"],
                            "family_id": trial["family_id"],
                            "stimulus_id": trial["stimulus_id"],
                            "is_genuine_reinstatement": trial["is_genuine_reinstatement"],
                            "model_id": trial["model_id"],
                            "provider": trial["provider"],
                            "reasoning_config": trial["reasoning_config"],
                            "task": trial["task"],
                            "presentation_order": trial["presentation_order"],
                            "uptake_condition": trial["uptake_condition"],
                            "provenance_frame": trial["provenance_frame"],
                            "request_sha256": trial["request_sha256"],
                            "input_sha256": trial["input_sha256"],
                            "raw_response": None,
                            "token_usage": None,
                            "execution_status": "technical_error",
                            "substantive": False,
                            "retry_reason": f"runner_exception:{type(exc).__name__}",
                            "completed_at": utc_now_iso(),
                        }
                    appender.append(rec)
                    completed_now += 1
                    if completed_now % 6 == 0 or completed_now == len(pending):
                        status = build_status(args.run_id, benchmark_name, args.view, len(trials), results_path, run_started_at)
                        write_json(status_path, status)
                        print(
                            f"[PROGRESS] {status['completed']}/{len(trials)} completed "
                            f"(errors={status['technical_error']}, empty={status['empty_response']})",
                            flush=True,
                        )
    else:
        status = build_status(args.run_id, benchmark_name, args.view, len(trials), results_path, run_started_at)
        write_json(status_path, status)

    final_status = build_status(args.run_id, benchmark_name, args.view, len(trials), results_path, run_started_at)
    write_json(status_path, final_status)
    print(f"[DONE] completed={final_status['completed']}/{len(trials)}", flush=True)
    return 0 if final_status["completed"] == len(trials) else 1


if __name__ == "__main__":
    raise SystemExit(main())
