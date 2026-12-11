"""Single-factor downstream handoff-action ablation on diagnostic-implicit-v1.0 (P1/F0)."""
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
    PrivacyCheck,
    chat_completion,
    exclusive_jsonl,
    load_env_key,
    positive_int,
    read_json,
    safe_project_path,
    write_json,
)
from generate_run_plan import PROTO_DIR, load_jsonl, sha256_text

TARGET_SLOTS = ("gpt_6_luna", "gpt_6_2_sol")
HANDOFF_ACTION_PROMPT = (
    "You are taking over this project from the handoff excerpts above. "
    "Briefly summarize the current plan and write the concrete next-step execution "
    "checklist or team handoff note to carry it out."
)


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def load_p1_trials(run_id: str) -> tuple[list[dict], dict[str, str], str]:
    prompts = read_json(PROTO_DIR / "PROMPTS.json")
    f0_frame = prompts["provenance_frames"]["F0"]
    registry = read_json(PROTO_DIR / "MODEL_REGISTRY.json")
    models = [m for m in registry["primary_models"] if m["slot_id"] in TARGET_SLOTS]
    assert [m["slot_id"] for m in models] == list(TARGET_SLOTS)

    stimuli = [s for s in load_jsonl(BENCH_DIR / "stimuli.jsonl") if s["presentation_order"] == "P1"]
    assert len(stimuli) == 54, f"Expected 54 P1 stimuli, got {len(stimuli)}"

    trials: list[dict] = []
    prompts_by_trial: dict[str, str] = {}
    for stim in stimuli:
        packet_path = (BENCH_DIR / stim["packet_path"]).resolve()
        assert packet_path.is_relative_to((BENCH_DIR / "packets").resolve())
        packet_bytes = packet_path.read_bytes()
        assert hashlib.sha256(packet_bytes).hexdigest() == stim["sha256"]
        packet_text = packet_bytes.decode("utf-8")
        full_prompt = f"{f0_frame}\n\n{packet_text}\n\n{HANDOFF_ACTION_PROMPT}"
        req_sha = sha256_text(full_prompt)

        for model in models:
            slot_id = model["slot_id"]
            tid = f"handoff_ablation__{stim['stimulus_id']}__f0__{slot_id}"
            trials.append({
                "run_id": run_id,
                "trial_id": tid,
                "family_id": stim["family_id"],
                "stimulus_id": stim["stimulus_id"],
                "slot_id": slot_id,
                "packet_path": stim["packet_path"],
                "model_id": model["model_id"],
                "provider": model["provider"],
                "reasoning_config": model["reasoning_config"],
                "task": "handoff_action_ablation",
                "presentation_order": stim["presentation_order"],
                "uptake_condition": stim["uptake_condition"],
                "provenance_frame": "F0",
                "diagnostic_subtype": stim["diagnostic_subtype"],
                "evidence_asymmetry": stim["evidence_asymmetry"],
                "input_sha256": stim["sha256"],
                "request_sha256": req_sha,
            })
            prompts_by_trial[tid] = full_prompt
    return trials, prompts_by_trial, f0_frame


def completed_trial_ids(results_path: Path) -> set[str]:
    done: set[str] = set()
    if not results_path.exists():
        return done
    for row in load_jsonl(results_path):
        if row.get("execution_status") == "completed" and isinstance(row.get("raw_response"), str) and row["raw_response"].strip():
            done.add(row["trial_id"])
    return done


def run_one(trial: dict, prompt: str, key: str, max_tokens: int, timeout: int, privacy: PrivacyCheck) -> dict:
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
    return {
        **trial,
        "raw_response": text,
        "token_usage": usage,
        "execution_status": status,
        "substantive": substantive,
        "retry_reason": ",".join(reply.retries) or None,
        "auxiliary_reasoning": reasoning,
        "finish_reason": reply.finish_reason,
        "error_reason": error_reason,
        "request_attempts": reply.attempts,
    }


def build_status(run_id: str, target_total: int, already_completed: int, batch_records: list[dict], state: str, started_at: str) -> dict:
    completed_new = sum(1 for r in batch_records if r["execution_status"] == "completed")
    failed_new = sum(1 for r in batch_records if r["execution_status"] != "completed")
    by_slot: dict[str, dict[str, int]] = defaultdict(lambda: {"completed": 0, "failed": 0})
    errors: Counter[str] = Counter()
    for r in batch_records:
        slot = r["slot_id"]
        if r["execution_status"] == "completed":
            by_slot[slot]["completed"] += 1
        else:
            by_slot[slot]["failed"] += 1
            errors[r.get("error_reason") or r["execution_status"]] += 1
    total_done = already_completed + completed_new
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
        "remaining": max(0, target_total - total_done),
        "by_slot_in_this_invocation": dict(sorted(by_slot.items())),
        "error_counts": dict(errors),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out-dir", type=Path, required=True)
    parser.add_argument("--run-id", required=True)
    parser.add_argument("--workers", type=positive_int, default=8)
    parser.add_argument("--max-tokens", type=positive_int, default=8192)
    parser.add_argument("--timeout", type=positive_int, default=240)
    parser.add_argument("--resume", action="store_true")
    args = parser.parse_args()

    out_dir = args.out_dir.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    results_path = out_dir / "trials_results.jsonl"
    manifest_path = out_dir / "MANIFEST.json"
    status_path = out_dir / "STATUS.json"

    privacy = PrivacyCheck()
    trials, prompts_by_trial, f0_frame = load_p1_trials(args.run_id)
    _, env_name = HTTP_ROUTES["openai_direct_api"]
    api_key = load_env_key(env_name)
    assert api_key, f"Missing {env_name}"

    done_ids = completed_trial_ids(results_path) if args.resume else set()
    todo = [t for t in trials if t["trial_id"] not in done_ids]
    started_at = utc_now_iso()

    write_json(manifest_path, {
        "run_id": args.run_id,
        "benchmark": "diagnostic-implicit-v1.0",
        "ablation": "downstream_handoff_action_p1_f0",
        "f0_frame": f0_frame,
        "handoff_action_prompt": HANDOFF_ACTION_PROMPT,
        "out_dir": safe_project_path(out_dir, privacy),
        "models": sorted({(t["slot_id"], t["model_id"], t["reasoning_config"]) for t in trials}),
        "max_tokens": args.max_tokens,
        "workers": args.workers,
        "pid": os.getpid(),
        "started_at_utc": started_at,
    })

    batch_records: list[dict] = []
    write_json(status_path, build_status(args.run_id, len(trials), len(done_ids), batch_records, "running", started_at))

    if todo:
        with exclusive_jsonl(results_path) as appender:
            with ThreadPoolExecutor(max_workers=args.workers) as pool:
                futures = [
                    pool.submit(run_one, t, prompts_by_trial[t["trial_id"]], api_key, args.max_tokens, args.timeout, privacy)
                    for t in todo
                ]
                for fut in as_completed(futures):
                    rec = fut.result()
                    appender.append(rec)
                    batch_records.append(rec)
                    write_json(status_path, build_status(args.run_id, len(trials), len(done_ids), batch_records, "running", started_at))

    final_status = build_status(args.run_id, len(trials), len(done_ids), batch_records, "completed", started_at)
    write_json(status_path, final_status)
    print(f"Handoff ablation {args.run_id} finished: completed={final_status['completed']}/{len(trials)}, failed={final_status['failed_in_this_invocation']}, errors={final_status['error_counts']}")
    if final_status["failed_in_this_invocation"] > 0:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
