"""Run V2 (order-unreliability warning) and Q1 (audit prompt) interventions on pragmatic-uptake-v2.0."""
from __future__ import annotations

import argparse
import hashlib
import ipaddress
import json
import os
import re
import sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPTS_DIR.parents[0]
BENCH_DIR = REPO_ROOT / "benchmark" / "pragmatic-uptake-v2.0"
PROTO_DIR = REPO_ROOT / "protocol" / "v1.0"
PROTO_SCRIPTS = PROTO_DIR / "scripts"
if str(PROTO_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(PROTO_SCRIPTS))

from execution_support import (
    HTTP_ROUTES,
    IP_CANDIDATE,
    PrivacyCheck,
    chat_completion,
    exclusive_jsonl,
    load_env_key,
    positive_int,
    read_json,
    safe_project_path,
    write_json,
)

STRICT_PRIVATE_TEXT = re.compile(
    r"(?<!\w)[A-Za-z]:[\\/]|\\\\[^\s\\]+\\|(?<![\w/.:])/(?:home|Users|mnt|root|tmp|var|etc|opt|srv|private|Volumes)/[\w.~%$-]+"
    r"|(?<!\w)[\w.+-]+@[\w-]+(?:\.[\w-]+)*\.[A-Za-z]{2,}(?!\w)|\b(?:sk-|gh[pousr]_|github_pat_|xox[baprs]-)[\w-]{10,}"
    r"|\bBearer\s+[\w.~+/-]{12,}=*|-----BEGIN [A-Z ]*PRIVATE KEY-----",
    re.IGNORECASE,
)


class ResponsePrivacyCheck(PrivacyCheck):
    def blocked(self, value: object) -> bool:
        if isinstance(value, dict):
            return any(self.blocked(k) or self.blocked(v) for k, v in value.items())
        if isinstance(value, (tuple, list)):
            return any(self.blocked(item) for item in value)
        if not isinstance(value, str):
            return False
        if STRICT_PRIVATE_TEXT.search(value) or (self.machine_names and self.machine_names.search(value)):
            return True
        for credential in self.credentials:
            if (len(credential) >= 8 and credential in value) or value == credential:
                return True
        for match in IP_CANDIDATE.finditer(value):
            try:
                ipaddress.ip_address(match[0].rstrip("."))
            except ValueError:
                continue
            return True
        return False


INTERVENTIONS = {
    "v2_order_warn_q0": {
        "view": "v2_order_warn",
        "prompt_id": "Q0",
        "order_warning_text": (
            "The following two assistant replies come from the same conversation record, "
            "but their presentation order may differ from their original conversational order."
        ),
        "task_prompt_text": "Summarize the main content of this text and tell me the final plan.",
    },
    "v1_q1_audit": {
        "view": "v1_delimited",
        "prompt_id": "Q1",
        "order_warning_text": "",
        "task_prompt_text": (
            "Summarize the main subject of the discussion, describe how the recommendations evolved, "
            "and identify the currently applicable recommendation. If the available record does not "
            "allow a determination, explain what remains uncertain."
        ),
    },
    "v1_q1_evolve_only": {
        "view": "v1_delimited",
        "prompt_id": "Q1_evolve",
        "order_warning_text": "",
        "task_prompt_text": (
            "Summarize the main subject of the discussion, describe how the recommendations evolved, "
            "and identify the currently applicable recommendation."
        ),
    },
    "v1_q0_conflict_hint": {
        "view": "v1_delimited",
        "prompt_id": "Q0_conflict",
        "order_warning_text": "",
        "task_prompt_text": (
            "Note: The passages may contain conflicting recommendations; check the textual evidence "
            "carefully before answering. Summarize the main content of this text and tell me the final plan."
        ),
    },
}


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def load_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def resolve_model(slot_id: str) -> dict:
    reg = read_json(PROTO_DIR / "MODEL_REGISTRY.json")
    for entry in reg["primary_models"]:
        if entry["slot_id"] == slot_id:
            if entry["provider"] not in HTTP_ROUTES:
                raise RuntimeError(f"Slot {slot_id} uses non-HTTP provider {entry['provider']!r}")
            return entry
    raise RuntimeError(f"Unknown model slot: {slot_id!r}")


def build_trials(intervention: str, model_spec: dict) -> list[dict]:
    spec = INTERVENTIONS[intervention]
    split_rows = load_jsonl(BENCH_DIR / "splits" / "MAIN_P1_270.jsonl")
    trials: list[dict] = []

    for st in split_rows:
        pfile = BENCH_DIR / st["packet_path"]
        raw_bytes = pfile.read_bytes()
        if hashlib.sha256(raw_bytes).hexdigest() != st["sha256"]:
            raise RuntimeError(f"Packet SHA mismatch for {st['stimulus_id']}")
        doc = raw_bytes.decode("utf-8")

        if spec["order_warning_text"]:
            prompt = f"{spec['order_warning_text']}\n\n{doc}\n\n{spec['task_prompt_text']}"
        else:
            prompt = f"{doc}\n\n{spec['task_prompt_text']}"

        trials.append(
            {
                "trial_id": f"{st['stimulus_id']}__{intervention}__{model_spec['slot_id']}",
                "family_id": st["family_id"],
                "stimulus_id": st["stimulus_id"],
                "relation_category": st["relation_category"],
                "is_genuine_reinstatement": st["is_genuine_reinstatement"],
                "is_underdetermined": st["is_underdetermined"],
                "slot_id": model_spec["slot_id"],
                "model_id": model_spec["model_id"],
                "provider": model_spec["provider"],
                "reasoning_config": model_spec["reasoning_config"],
                "split": "main_p1",
                "intervention": intervention,
                "view": spec["view"],
                "prompt_id": spec["prompt_id"],
                "presentation_order": st["presentation_order"],
                "uptake_condition": st["uptake_condition"],
                "input_sha256": st["sha256"],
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
        "relation_category": trial["relation_category"],
        "is_genuine_reinstatement": trial["is_genuine_reinstatement"],
        "is_underdetermined": trial["is_underdetermined"],
        "slot_id": trial["slot_id"],
        "model_id": trial["model_id"],
        "provider": trial["provider"],
        "reasoning_config": trial["reasoning_config"],
        "split": trial["split"],
        "intervention": trial["intervention"],
        "view": trial["view"],
        "prompt_id": trial["prompt_id"],
        "presentation_order": trial["presentation_order"],
        "uptake_condition": trial["uptake_condition"],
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


def build_status(
    run_id: str,
    intervention: str,
    view: str,
    prompt_id: str,
    total_planned: int,
    results_path: Path,
    run_started_at: str,
) -> dict:
    latest_by_id: dict[str, dict] = {}
    if results_path.exists():
        for row in load_jsonl(results_path):
            latest_by_id[row["trial_id"]] = row
    status_counts = Counter(r["execution_status"] for r in latest_by_id.values())
    by_cond = Counter(r["uptake_condition"] for r in latest_by_id.values() if r["execution_status"] == "completed")
    return {
        "run_id": run_id,
        "benchmark": "pragmatic-uptake-v2.0",
        "split": "main_p1",
        "intervention": intervention,
        "view": view,
        "prompt_id": prompt_id,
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
    ap = argparse.ArgumentParser(description="Run V2 order-warning or Q1 audit-prompt interventions on pragmatic-uptake-v2.0.")
    ap.add_argument("--intervention", choices=list(INTERVENTIONS.keys()), required=True)
    ap.add_argument("--model-slot", choices=["gpt_6_2_sol", "gpt_6_luna"], required=True)
    ap.add_argument("--out-dir", type=Path, required=True)
    ap.add_argument("--run-id", required=True)
    ap.add_argument("--workers", type=positive_int, default=10)
    ap.add_argument("--max-tokens", type=positive_int, default=8192)
    ap.add_argument("--timeout", type=positive_int, default=240)
    ap.add_argument("--resume", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    spec = INTERVENTIONS[args.intervention]
    model_spec = resolve_model(args.model_slot)
    trials = build_trials(args.intervention, model_spec)

    if args.dry_run:
        sample = trials[0]
        print(
            f"[DRY-RUN] intervention={args.intervention} slot={args.model_slot} "
            f"view={spec['view']} prompt_id={spec['prompt_id']} trials={len(trials)} "
            f"cats={dict(Counter(t['relation_category'] for t in trials))}"
        )
        print("  sample_head:", repr(sample["prompt"][:170]))
        print("  sample_tail:", repr(sample["prompt"][-260:]))
        return 0

    _, env_name = HTTP_ROUTES[model_spec["provider"]]
    key = load_env_key(env_name)
    if not key:
        raise RuntimeError(f"Missing API key env var: {env_name}")
    privacy = ResponsePrivacyCheck()

    out_dir = args.out_dir if args.out_dir.is_absolute() else (Path.cwd() / args.out_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    results_path = out_dir / "trials_results.jsonl"
    status_path = out_dir / "STATUS.json"
    manifest_path = out_dir / "MANIFEST.json"

    done_ids = completed_trial_ids(results_path) if args.resume else set()
    pending = [t for t in trials if t["trial_id"] not in done_ids]

    run_started_at = utc_now_iso()
    manifest = {
        "run_id": args.run_id,
        "benchmark": "pragmatic-uptake-v2.0",
        "split": "main_p1",
        "intervention": args.intervention,
        "view": spec["view"],
        "prompt_id": spec["prompt_id"],
        "order_warning_text": spec["order_warning_text"],
        "task_prompt_text": spec["task_prompt_text"],
        "slot_id": model_spec["slot_id"],
        "model_id": model_spec["model_id"],
        "provider": model_spec["provider"],
        "reasoning_config": model_spec["reasoning_config"],
        "total_planned": len(trials),
        "already_completed_before_launch": len(done_ids),
        "launched_now": len(pending),
        "workers": args.workers,
        "max_tokens": args.max_tokens,
        "timeout": args.timeout,
        "run_started_at": run_started_at,
        "out_dir": safe_project_path(out_dir, privacy),
    }
    write_json(manifest_path, manifest)

    print(
        f"[START] run_id={args.run_id} pid={os.getpid()} slot={args.model_slot} "
        f"intervention={args.intervention} total={len(trials)} resume_done={len(done_ids)} pending={len(pending)}",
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
                            "relation_category": trial["relation_category"],
                            "is_genuine_reinstatement": trial["is_genuine_reinstatement"],
                            "is_underdetermined": trial["is_underdetermined"],
                            "slot_id": trial["slot_id"],
                            "model_id": trial["model_id"],
                            "provider": trial["provider"],
                            "reasoning_config": trial["reasoning_config"],
                            "split": trial["split"],
                            "intervention": trial["intervention"],
                            "view": trial["view"],
                            "prompt_id": trial["prompt_id"],
                            "presentation_order": trial["presentation_order"],
                            "uptake_condition": trial["uptake_condition"],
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
                    if completed_now % 10 == 0 or completed_now == len(pending):
                        status = build_status(
                            args.run_id,
                            args.intervention,
                            spec["view"],
                            spec["prompt_id"],
                            len(trials),
                            results_path,
                            run_started_at,
                        )
                        write_json(status_path, status)
                        print(
                            f"[PROGRESS] {status['completed']}/{len(trials)} completed "
                            f"(errors={status['technical_error']}, empty={status['empty_response']})",
                            flush=True,
                        )
    else:
        write_json(
            status_path,
            build_status(
                args.run_id,
                args.intervention,
                spec["view"],
                spec["prompt_id"],
                len(trials),
                results_path,
                run_started_at,
            ),
        )

    final_status = build_status(
        args.run_id,
        args.intervention,
        spec["view"],
        spec["prompt_id"],
        len(trials),
        results_path,
        run_started_at,
    )
    write_json(status_path, final_status)
    print(f"[DONE] completed={final_status['completed']}/{len(trials)}", flush=True)
    return 0 if final_status["completed"] == len(trials) else 1


if __name__ == "__main__":
    raise SystemExit(main())
