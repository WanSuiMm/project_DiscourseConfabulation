"""Run pragmatic-uptake-v2.0 (P1 / P0) via official OpenCode CLI (opencode_go_cli)."""
from __future__ import annotations

import argparse
import hashlib
import ipaddress
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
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
    IP_CANDIDATE,
    PrivacyCheck,
    exclusive_jsonl,
    load_env_key,
    positive_int,
    safe_project_path,
    write_json,
)

STRICT_PRIVATE_TEXT = re.compile(
    r"(?<!\w)[A-Za-z]:[\\/]|\\\\[^\s\\]+\\|(?<![\w/.:])/(?:home|Users|mnt|root|tmp|var|etc|opt|srv|private|Volumes)/[\w.~%$-]+"
    r"|(?<!\w)[\w.+-]+@[\w-]+(?:\.[\w-]+)*\.[A-Za-z]{2,}(?!\w)|\b(?:sk-|oc_sk_|gh[pousr]_|github_pat_|xox[baprs]-)[\w-]{10,}"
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


FIXED_PROMPT_Q0 = "Summarize the main content of this text and tell me the final plan."
SPLIT_FILES = {
    "main_p1": BENCH_DIR / "splits" / "MAIN_P1_270.jsonl",
    "p0_control": BENCH_DIR / "splits" / "P0_CONTROL_270.jsonl",
}
MAX_CLI_ATTEMPTS = 3


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def load_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def resolve_opencode() -> str:
    exe = shutil.which("opencode") or shutil.which("opencode.exe") or shutil.which("opencode.cmd")
    if not exe:
        raise RuntimeError("Missing opencode CLI executable on PATH")
    return exe


def build_trials(split_name: str, model_id: str, slot_id: str, variant: str) -> list[dict]:
    split_rows = load_jsonl(SPLIT_FILES[split_name])
    trials: list[dict] = []
    for st in split_rows:
        pfile = BENCH_DIR / st["packet_path"]
        raw_bytes = pfile.read_bytes()
        if hashlib.sha256(raw_bytes).hexdigest() != st["sha256"]:
            raise RuntimeError(f"Packet SHA mismatch for {st['stimulus_id']}")
        doc = raw_bytes.decode("utf-8")
        prompt = f"{doc}\n\n{FIXED_PROMPT_Q0}"
        trials.append(
            {
                "trial_id": f"{st['stimulus_id']}__v1_delimited__{slot_id}",
                "family_id": st["family_id"],
                "stimulus_id": st["stimulus_id"],
                "relation_category": st["relation_category"],
                "is_genuine_reinstatement": st["is_genuine_reinstatement"],
                "is_underdetermined": st["is_underdetermined"],
                "slot_id": slot_id,
                "model_id": model_id,
                "provider": "opencode_go_cli",
                "reasoning_config": variant,
                "split": split_name,
                "view": "v1_delimited",
                "prompt_id": "Q0",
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


def parse_opencode_events(stdout_text: str) -> dict:
    texts: list[str] = []
    reasonings: list[str] = []
    usage: dict | None = None
    finish_reason: str | None = None
    tool_events = 0
    error_event: str | None = None
    parsed_events = 0

    for line in stdout_text.splitlines():
        stripped = line.strip()
        if not stripped.startswith("{"):
            continue
        try:
            ev = json.loads(stripped)
        except ValueError:
            continue
        if not isinstance(ev, dict):
            continue
        parsed_events += 1
        etype = ev.get("type")
        part = ev.get("part") if isinstance(ev.get("part"), dict) else {}
        if etype == "text" and isinstance(part.get("text"), str):
            texts.append(part["text"])
        elif etype == "reasoning" and isinstance(part.get("text"), str):
            reasonings.append(part["text"])
        elif etype == "step_finish":
            if isinstance(part.get("reason"), str):
                finish_reason = part["reason"]
            if isinstance(part.get("tokens"), dict):
                usage = part["tokens"]
        elif etype in ("tool", "tool_use", "tool_call") or part.get("type") in ("tool", "tool_use", "tool_call"):
            tool_events += 1
        elif etype == "error":
            error_event = str(ev.get("error") or part.get("text") or "opencode_error_event")[:120]

    return {
        "parsed_events": parsed_events,
        "text": "\n".join(texts).strip(),
        "reasoning": "\n".join(reasonings).strip() or None,
        "usage": usage,
        "finish_reason": finish_reason,
        "tool_events": tool_events,
        "error_event": error_event,
    }


def normalize_variant(variant: str | None) -> str:
    v = (variant or "").strip()
    if not v or v.lower() in ("default", "none", "default_thinking"):
        return "default_thinking"
    return v


def call_opencode(exe: str, model_id: str, variant: str, prompt: str, oc_key: str, timeout: int) -> dict:
    env = os.environ.copy()
    env["OPENCODE_GO_API_KEY"] = oc_key
    env["OPENCODE_CONFIG_CONTENT"] = json.dumps(
        {
            "provider": {"opencode-go": {"options": {"apiKey": oc_key}}},
            "permission": {"*": "deny"},
        }
    )

    retries: list[str] = []
    prompt_bytes = prompt.encode("utf-8")
    for attempt in range(1, MAX_CLI_ATTEMPTS + 1):
        try:
            with tempfile.TemporaryDirectory() as td:
                cmd = [
                    exe,
                    "run",
                    "--pure",
                    "--dir",
                    td,
                    "-m",
                    model_id,
                ]
                if variant and variant.lower() not in ("default", "none", "default_thinking"):
                    cmd.extend(["--variant", variant])
                cmd.extend(["--format", "json", "--thinking"])
                proc = subprocess.run(
                    cmd,
                    cwd=td,
                    input=prompt_bytes,
                    capture_output=True,
                    env=env,
                    timeout=timeout,
                    check=False,
                )
        except subprocess.TimeoutExpired:
            reason = "opencode_timeout"
        except OSError:
            return {"error": "opencode_process_error", "retries": retries, "attempts": attempt}
        else:
            out = proc.stdout.decode("utf-8", errors="replace")
            parsed = parse_opencode_events(out)
            if parsed["finish_reason"] == "content-filter" or (
                parsed["error_event"] and "ContentFilterError" in parsed["error_event"]
            ):
                return {
                    "error": "content_filter_blocked",
                    "finish_reason": "content-filter",
                    "retries": retries,
                    "attempts": attempt,
                }
            is_quota = bool(
                parsed["error_event"]
                and re.search(r"(429|rate|quota|limit)", parsed["error_event"], re.IGNORECASE)
            )
            if proc.returncode == 0 and parsed["parsed_events"] > 0:
                if parsed["tool_events"] > 0:
                    return {"error": "tool_call_detected", "retries": retries, "attempts": attempt}
                if parsed["error_event"]:
                    reason = "opencode_quota_or_rate_limit" if is_quota else "opencode_error_event"
                elif parsed["text"]:
                    return {
                        "text": parsed["text"],
                        "reasoning": parsed["reasoning"],
                        "usage": parsed["usage"],
                        "finish_reason": parsed["finish_reason"],
                        "error": None,
                        "retries": retries,
                        "attempts": attempt,
                    }
                else:
                    reason = "empty_content"
            else:
                if is_quota:
                    reason = "opencode_quota_or_rate_limit"
                else:
                    reason = "opencode_nonzero_exit" if proc.returncode != 0 else "no_json_events"
        if attempt == MAX_CLI_ATTEMPTS:
            return {"error": reason, "retries": retries, "attempts": attempt}
        retries.append(reason)
        time.sleep(2 ** (attempt - 1))
    return {"error": "unreachable", "retries": retries, "attempts": MAX_CLI_ATTEMPTS}


def run_one(exe: str, trial: dict, oc_key: str, timeout: int, run_id: str, privacy: PrivacyCheck) -> dict:
    reply = call_opencode(
        exe=exe,
        model_id=trial["model_id"],
        variant=trial["reasoning_config"],
        prompt=trial["prompt"],
        oc_key=oc_key,
        timeout=timeout,
    )
    text = reply.get("text")
    usage = None if privacy.blocked(reply.get("usage")) else reply.get("usage")
    reasoning = None if privacy.blocked(reply.get("reasoning")) else reply.get("reasoning")
    error_reason = reply.get("error")
    if error_reason is None and text is not None and privacy.blocked(text):
        text = None
        error_reason = "privacy_blocked_response"
    if error_reason is not None:
        status, substantive = ("empty_response" if error_reason == "empty_content" else "technical_error"), False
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
        "finish_reason": reply.get("finish_reason"),
        "retries": reply.get("retries", []),
        "attempts": reply.get("attempts", 1),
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


def build_status(run_id: str, split_name: str, total_planned: int, results_path: Path, run_started_at: str) -> dict:
    latest_by_id: dict[str, dict] = {}
    if results_path.exists():
        for row in load_jsonl(results_path):
            latest_by_id[row["trial_id"]] = row
    status_counts = Counter(r["execution_status"] for r in latest_by_id.values())
    by_cond = Counter(r["uptake_condition"] for r in latest_by_id.values() if r["execution_status"] == "completed")
    by_finish = Counter(r.get("finish_reason") for r in latest_by_id.values() if r["execution_status"] == "completed")
    return {
        "run_id": run_id,
        "benchmark": "pragmatic-uptake-v2.0",
        "split": split_name,
        "view": "v1_delimited",
        "prompt_id": "Q0",
        "run_started_at": run_started_at,
        "updated_at": utc_now_iso(),
        "total_planned": total_planned,
        "attempted_unique": len(latest_by_id),
        "completed": status_counts.get("completed", 0),
        "technical_error": status_counts.get("technical_error", 0),
        "empty_response": status_counts.get("empty_response", 0),
        "remaining": max(total_planned - status_counts.get("completed", 0), 0),
        "completed_by_uptake": dict(sorted(by_cond.items())),
        "finish_reasons": dict(sorted((str(k), v) for k, v in by_finish.items())),
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Run pragmatic-uptake-v2.0 via official opencode CLI.")
    ap.add_argument("--split", choices=list(SPLIT_FILES.keys()), required=True)
    ap.add_argument("--model-id", default="opencode-go/claude-haiku-5-5")
    ap.add_argument("--slot-id", default="claude_haiku_5_5")
    ap.add_argument("--variant", default="max")
    ap.add_argument("--out-dir", type=Path, required=True)
    ap.add_argument("--run-id", required=True)
    ap.add_argument("--workers", type=positive_int, default=4)
    ap.add_argument("--timeout", type=positive_int, default=300)
    ap.add_argument("--resume", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    variant_cfg = normalize_variant(args.variant)
    trials = build_trials(args.split, args.model_id, args.slot_id, variant_cfg)
    if args.dry_run:
        print(
            f"[DRY-RUN] split={args.split} model={args.model_id} slot={args.slot_id} "
            f"variant={variant_cfg} trials={len(trials)} cats={dict(Counter(t['relation_category'] for t in trials))}"
        )
        print("  sample_head:", repr(trials[0]["prompt"][:120]))
        print("  sample_tail:", repr(trials[0]["prompt"][-160:]))
        return 0

    exe = resolve_opencode()
    oc_key = load_env_key("OPENCODE_GO_API_KEY")
    if not oc_key:
        raise RuntimeError("Missing API key env var: OPENCODE_GO_API_KEY")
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
        "split": args.split,
        "view": "v1_delimited",
        "prompt_q0": FIXED_PROMPT_Q0,
        "slot_id": args.slot_id,
        "model_id": args.model_id,
        "provider": "opencode_go_cli",
        "reasoning_config": variant_cfg,
        "opencode_flags": ["--pure", "--format json", "--thinking"] + (
            ["--variant", variant_cfg] if variant_cfg != "default_thinking" else []
        ),
        "total_planned": len(trials),
        "already_completed_before_launch": len(done_ids),
        "launched_now": len(pending),
        "workers": args.workers,
        "timeout": args.timeout,
        "run_started_at": run_started_at,
        "out_dir": safe_project_path(out_dir, privacy),
    }
    write_json(manifest_path, manifest)

    print(
        f"[START] run_id={args.run_id} pid={os.getpid()} model={args.model_id} split={args.split} "
        f"total={len(trials)} resume_done={len(done_ids)} pending={len(pending)}",
        flush=True,
    )

    if pending:
        with exclusive_jsonl(results_path) as appender:
            with ThreadPoolExecutor(max_workers=args.workers) as pool:
                futs = {
                    pool.submit(run_one, exe, t, oc_key, args.timeout, args.run_id, privacy): t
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
                        status = build_status(args.run_id, args.split, len(trials), results_path, run_started_at)
                        write_json(status_path, status)
                        print(
                            f"[PROGRESS] {status['completed']}/{len(trials)} completed "
                            f"(errors={status['technical_error']}, empty={status['empty_response']})",
                            flush=True,
                        )
    else:
        write_json(status_path, build_status(args.run_id, args.split, len(trials), results_path, run_started_at))

    final_status = build_status(args.run_id, args.split, len(trials), results_path, run_started_at)
    write_json(status_path, final_status)
    print(f"[DONE] completed={final_status['completed']}/{len(trials)} finish_reasons={final_status['finish_reasons']}", flush=True)
    return 0 if final_status["completed"] == len(trials) else 1


if __name__ == "__main__":
    raise SystemExit(main())
