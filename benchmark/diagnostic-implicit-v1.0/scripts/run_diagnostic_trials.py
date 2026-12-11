"""Protocol-v1.0-compatible trial runner for benchmark/diagnostic-implicit-v1.0."""
from __future__ import annotations

import argparse
import hashlib
import os
import sys
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path

BENCH_DIR = Path(__file__).resolve().parents[1]
REPO_ROOT = BENCH_DIR.parents[1]
PROTO_SCRIPTS = REPO_ROOT / "protocol" / "v1.0" / "scripts"
if str(PROTO_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(PROTO_SCRIPTS))

from execution_support import (
    HTTP_ROUTES,
    TRIAL_VALIDATOR,
    ExecutionError,
    PrivacyCheck,
    chat_completion,
    exclusive_jsonl,
    load_env_key,
    positive_int,
    read_json,
    require_valid,
    safe_project_path,
    write_json,
)
from generate_run_plan import PROTO_DIR, load_jsonl, render_prompt, sha256_text

DEFAULT_PLAN = BENCH_DIR / "splits" / "RUN_PLAN_DIAGNOSTIC_18_TASK_A_LUNA_SOL.jsonl"


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class DiagnosticInputs:
    def __init__(self) -> None:
        self.prompts = read_json(PROTO_DIR / "PROMPTS.json")
        self.stimuli = {row["stimulus_id"]: row for row in load_jsonl(BENCH_DIR / "stimuli.jsonl")}

    def rebuild(self, trial: dict) -> str:
        require_valid(TRIAL_VALIDATOR, trial, "invalid_trial_schema")
        stim = self.stimuli.get(trial["stimulus_id"])
        if stim is None or any(
            trial[k] != stim[k] for k in ("family_id", "presentation_order", "uptake_condition")
        ):
            raise ExecutionError("stimulus_metadata_mismatch")
        packet_path = trial.get("packet_path", stim["packet_path"])
        resolved = (BENCH_DIR / packet_path).resolve()
        if packet_path != stim["packet_path"] or not resolved.is_relative_to((BENCH_DIR / "packets").resolve()):
            raise ExecutionError("packet_path_mismatch")
        packet_bytes = resolved.read_bytes()
        if hashlib.sha256(packet_bytes).hexdigest() != trial["input_sha256"] or trial["input_sha256"] != stim["sha256"]:
            raise ExecutionError("packet_hash_mismatch")
        packet_text = packet_bytes.decode("utf-8")
        prompt = render_prompt(self.prompts, stim, packet_text, trial)
        if sha256_text(prompt) != trial["request_sha256"]:
            raise ExecutionError("request_hash_mismatch")
        return prompt


def completed_trial_ids(results_path: Path) -> set[str]:
    done: set[str] = set()
    if not results_path.exists():
        return done
    for row in load_jsonl(results_path):
        if row.get("execution_status") == "completed" and isinstance(row.get("raw_response"), str) and row["raw_response"].strip():
            done.add(row["trial_id"])
    return done


def select_trials(plan: list[dict], done: set[str], limit_per_slot: int | None) -> list[dict]:
    pending = [t for t in plan if t["trial_id"] not in done]
    if limit_per_slot is None:
        return pending
    counts: Counter[str] = Counter()
    chosen: list[dict] = []
    for trial in pending:
        slot = trial["slot_id"]
        if counts[slot] < limit_per_slot:
            chosen.append(trial)
            counts[slot] += 1
    return chosen


def run_one(trial: dict, prompt: str, key: str, max_tokens: int, timeout: int, run_id: str, privacy: PrivacyCheck) -> dict:
    reply = chat_completion(
        provider=trial["provider"],
        model=trial["model_id"],
        prompt=prompt,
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
        status = "technical_error"
        substantive = False
    elif isinstance(text, str) and text.strip():
        status = "completed"
        substantive = True
    else:
        status = "empty_response"
        substantive = False

    record = {
        "run_id": run_id,
        "trial_id": trial["trial_id"],
        "family_id": trial["family_id"],
        "stimulus_id": trial["stimulus_id"],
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
        "retry_reason": ",".join(reply.retries) or None,
        "slot_id": trial["slot_id"],
        "packet_path": trial["packet_path"],
        "auxiliary_reasoning": reasoning,
        "finish_reason": reply.finish_reason,
        "error_reason": error_reason,
        "request_attempts": reply.attempts,
    }
    require_valid(TRIAL_VALIDATOR, record, "invalid_output_trial_record")
    return record


def build_status(
    run_id: str,
    target_total: int,
    already_completed: int,
    batch_records: list[dict],
    state: str,
    started_at: str,
) -> dict:
    completed_new = sum(1 for r in batch_records if r["execution_status"] == "completed")
    failed_new = sum(1 for r in batch_records if r["execution_status"] != "completed")
    by_slot: dict[str, dict[str, int]] = defaultdict(lambda: {"completed": 0, "failed": 0})
    error_counts: Counter[str] = Counter()
    for r in batch_records:
        slot = r["slot_id"]
        if r["execution_status"] == "completed":
            by_slot[slot]["completed"] += 1
        else:
            by_slot[slot]["failed"] += 1
            error_counts[r.get("error_reason") or r["execution_status"]] += 1
    total_done = already_completed + completed_new
    remaining = max(0, target_total - total_done)
    return {
        "run_id": run_id,
        "state": state,
        "started_at_utc": started_at,
        "updated_at_utc": utc_now_iso(),
        "target_total": target_total,
        "reused_completed": already_completed,
        "completed": total_done,
        "completed_in_this_invocation": completed_new,
        "failed_in_this_invocation": failed_new,
        "remaining": remaining,
        "by_slot_in_this_invocation": dict(sorted(by_slot.items())),
        "error_counts": dict(error_counts),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plan", type=Path, default=DEFAULT_PLAN)
    parser.add_argument("--out-dir", type=Path, required=True)
    parser.add_argument("--run-id", required=True)
    parser.add_argument("--workers", type=positive_int, default=8)
    parser.add_argument("--max-tokens", type=positive_int, default=8192)
    parser.add_argument("--timeout", type=positive_int, default=240)
    parser.add_argument("--limit-per-slot", type=positive_int, default=None)
    parser.add_argument("--resume", action="store_true")
    args = parser.parse_args()

    out_dir = args.out_dir.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    results_path = out_dir / "trials_results.jsonl"
    manifest_path = out_dir / "MANIFEST.json"
    status_path = out_dir / "STATUS.json"

    privacy = PrivacyCheck()
    inputs = DiagnosticInputs()
    plan_path = args.plan.resolve()
    plan = load_jsonl(plan_path)

    prompts_by_trial: dict[str, str] = {}
    providers_needed: set[str] = set()
    for trial in plan:
        prompts_by_trial[trial["trial_id"]] = inputs.rebuild(trial)
        providers_needed.add(trial["provider"])

    keys_by_provider: dict[str, str] = {}
    for prov in sorted(providers_needed):
        if prov not in HTTP_ROUTES:
            raise ExecutionError(f"unsupported_provider:{prov}")
        _, env_name = HTTP_ROUTES[prov]
        key = load_env_key(env_name)
        if not key:
            raise ExecutionError(f"missing_api_key:{env_name}")
        keys_by_provider[prov] = key

    done_ids = completed_trial_ids(results_path) if args.resume else set()
    todo = select_trials(plan, done_ids, args.limit_per_slot)
    target_total = len(plan) if args.limit_per_slot is None else len(todo)
    already_completed = len(done_ids) if args.limit_per_slot is None else 0
    started_at = utc_now_iso()

    manifest = {
        "run_id": args.run_id,
        "benchmark": "diagnostic-implicit-v1.0",
        "plan_path": safe_project_path(plan_path, privacy),
        "plan_sha256": sha256_file(plan_path),
        "out_dir": safe_project_path(out_dir, privacy),
        "models": sorted({(t["slot_id"], t["model_id"], t["reasoning_config"]) for t in plan}),
        "max_tokens": args.max_tokens,
        "timeout": args.timeout,
        "workers": args.workers,
        "limit_per_slot": args.limit_per_slot,
        "resume": args.resume,
        "pid": os.getpid(),
        "started_at_utc": started_at,
    }
    write_json(manifest_path, manifest)

    batch_records: list[dict] = []
    write_json(status_path, build_status(args.run_id, target_total, already_completed, batch_records, "running", started_at))

    if todo:
        with exclusive_jsonl(results_path) as appender:
            with ThreadPoolExecutor(max_workers=args.workers) as pool:
                futures = {
                    pool.submit(
                        run_one,
                        trial,
                        prompts_by_trial[trial["trial_id"]],
                        keys_by_provider[trial["provider"]],
                        args.max_tokens,
                        args.timeout,
                        args.run_id,
                        privacy,
                    ): trial
                    for trial in todo
                }
                for fut in as_completed(futures):
                    rec = fut.result()
                    appender.append(rec)
                    batch_records.append(rec)
                    write_json(status_path, build_status(args.run_id, target_total, already_completed, batch_records, "running", started_at))

    final_status = build_status(args.run_id, target_total, already_completed, batch_records, "completed", started_at)
    write_json(status_path, final_status)
    print(
        f"Run {args.run_id} finished: completed={final_status['completed']}/{target_total}, "
        f"failed_in_batch={final_status['failed_in_this_invocation']}, errors={final_status['error_counts']}"
    )
    if final_status["failed_in_this_invocation"] > 0:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
