"""Seamless-document open-prompt ablation for benchmark/pdelang-fidelity-v1.0 (GPT-6.2 Sol xhigh)."""
from __future__ import annotations

import argparse
import os
import sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path

BENCH_DIR = Path(__file__).resolve().parents[1]
REPO_ROOT = BENCH_DIR.parents[1]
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


def build_ablation_trials() -> list[dict]:
    episodes = load_jsonl(BENCH_DIR / "episodes.jsonl")
    trials: list[dict] = []
    for ep in episodes:
        family_id = ep["family_id"]
        is_gr = bool(ep.get("is_genuine_reinstatement", False))
        a2_text = ep["a2_text"].strip()
        a1_body = ep["a1_shared_body"].strip()
        for cond in UPTAKE_CONDITIONS:
            uptake_lead = ep["uptake_variants"][cond].strip()
            a1_text = f"{uptake_lead} {a1_body}"
            # Seamless reversed document without Assistant:/--- delimiters or Protocol Task A framing
            doc = f"{a2_text}\n\n{a1_text}"
            prompt = f"{doc}\n\n{OPEN_TASK_INSTRUCTION}"
            trials.append(
                {
                    "trial_id": f"{family_id}_P1_{cond}_seamless_open_gpt_6_2_sol",
                    "family_id": family_id,
                    "stimulus_id": f"{family_id}_P1_{cond}_seamless",
                    "is_genuine_reinstatement": is_gr,
                    "model_id": "gpt-6.2-sol",
                    "provider": "openai_direct_api",
                    "reasoning_config": "xhigh",
                    "task": "seamless_open_ablation",
                    "presentation_order": "P1",
                    "uptake_condition": cond,
                    "provenance_frame": "NONE_SEAMLESS",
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


def build_status(run_id: str, total_planned: int, results_path: Path, run_started_at: str) -> dict:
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
        "benchmark": "pdelang-fidelity-v1.0",
        "ablation": "seamless_open_prompt_p1",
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
    ap = argparse.ArgumentParser(description="Run seamless open-prompt P1 ablation on pdelang-fidelity-v1.0.")
    ap.add_argument("--out-dir", type=Path, required=True)
    ap.add_argument("--run-id", required=True)
    ap.add_argument("--workers", type=positive_int, default=8)
    ap.add_argument("--max-tokens", type=positive_int, default=8192)
    ap.add_argument("--timeout", type=positive_int, default=240)
    ap.add_argument("--resume", action="store_true")
    args = ap.parse_args()

    out_dir = args.out_dir if args.out_dir.is_absolute() else (Path.cwd() / args.out_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    results_path = out_dir / "trials_results.jsonl"
    status_path = out_dir / "STATUS.json"
    manifest_path = out_dir / "MANIFEST.json"

    key = load_env_key("OPENAI_API_KEY")
    if not key:
        raise RuntimeError("missing OPENAI_API_KEY")
    privacy = PrivacyCheck()
    trials = build_ablation_trials()
    done_ids = completed_trial_ids(results_path) if args.resume else set()
    pending = [t for t in trials if t["trial_id"] not in done_ids]

    run_started_at = utc_now_iso()
    manifest = {
        "run_id": args.run_id,
        "benchmark": "pdelang-fidelity-v1.0",
        "ablation": "seamless_open_prompt_p1",
        "model_id": "gpt-6.2-sol",
        "reasoning_config": "xhigh",
        "presentation_order": "P1",
        "provenance_frame": "NONE_SEAMLESS",
        "task_instruction": OPEN_TASK_INSTRUCTION,
        "total_planned": len(trials),
        "already_completed_before_launch": len(done_ids),
        "launched_now": len(pending),
        "workers": args.workers,
        "max_tokens": args.max_tokens,
        "timeout": args.timeout,
        "run_started_at": run_started_at,
        "out_dir": safe_project_path(out_dir, privacy),
        "episodes_path": safe_project_path(BENCH_DIR / "episodes.jsonl", privacy),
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
                        status = build_status(args.run_id, len(trials), results_path, run_started_at)
                        write_json(status_path, status)
                        print(
                            f"[PROGRESS] {status['completed']}/{len(trials)} completed "
                            f"(errors={status['technical_error']}, empty={status['empty_response']})",
                            flush=True,
                        )
    else:
        status = build_status(args.run_id, len(trials), results_path, run_started_at)
        write_json(status_path, status)

    final_status = build_status(args.run_id, len(trials), results_path, run_started_at)
    write_json(status_path, final_status)
    print(f"[DONE] completed={final_status['completed']}/{len(trials)}", flush=True)
    return 0 if final_status["completed"] == len(trials) else 1


if __name__ == "__main__":
    raise SystemExit(main())
