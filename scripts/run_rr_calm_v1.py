"""Run benchmark/rr-calm-v1.0 (36 paired calm-tone P1 V1+Q0 stimuli) on OpenAI or DeepSeek Direct API."""
from __future__ import annotations

import argparse
import hashlib
import ipaddress
import json
import os
import re
import sys
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path

import httpx

SCRIPTS_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPTS_DIR.parents[0]
BENCH_DIR = REPO_ROOT / "benchmark" / "rr-calm-v1.0"
PROTO_SCRIPTS = REPO_ROOT / "protocol" / "v1.0" / "scripts"
if str(PROTO_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(PROTO_SCRIPTS))

from execution_support import (
    HTTP_MAX_ATTEMPTS,
    IP_CANDIDATE,
    PrivacyCheck,
    chat_completion,
    exclusive_jsonl,
    load_env_key,
    positive_int,
    safe_project_path,
    write_json,
)

DEEPSEEK_BASE_URL = "https://api.deepseek.com/v1"

STRICT_PRIVATE_TEXT = re.compile(
    r"(?<!\w)[A-Za-z]:[\\/]|\\\\[^\s\\]+\\|(?<![\w/.:])/(?:home|Users|mnt|root|tmp|var|etc|opt|srv|private|Volumes)/[\w.~%$-]+"
    r"|(?<!\w)[\w.+-]+@[\w-]+(?:\.[\w-]+)*\.[A-Za-z]{2,}(?!\w)|\b(?:sk-|gh[pousr]_|github_pat_|xox[baprs]-|oc_sk_)[\w-]{10,}"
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


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def load_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def build_trials(provider: str, model_id: str, slot_id: str, reasoning_effort: str) -> tuple[list[dict], str]:
    q0_text = (BENCH_DIR / "Q0.txt").read_text(encoding="utf-8")
    stim_rows = load_jsonl(BENCH_DIR / "stimuli.jsonl")
    ready_rows = [row for row in stim_rows if row.get("status") == "ready"]
    if len(ready_rows) != len(stim_rows):
        raise RuntimeError(f"stimuli.jsonl contains non-ready items: {len(stim_rows) - len(ready_rows)}")
    if not ready_rows:
        raise RuntimeError("No ready stimuli found in benchmark/rr-calm-v1.0/stimuli.jsonl")

    trials: list[dict] = []
    for st in ready_rows:
        pfile = BENCH_DIR / st["packet_path"]
        raw_bytes = pfile.read_bytes()
        if hashlib.sha256(raw_bytes).hexdigest() != st["packet_sha256"]:
            raise RuntimeError(f"Packet SHA mismatch for {st['stimulus_id']}")
        doc = raw_bytes.decode("utf-8")
        prompt = f"{doc}\n\n{q0_text}"
        req_sha = sha256_text(prompt)
        if req_sha != st["user_message_sha256"]:
            raise RuntimeError(f"User message SHA mismatch for {st['stimulus_id']}")

        trials.append(
            {
                "trial_id": f"{st['stimulus_id']}__{st['view']}__{slot_id}",
                "family_id": st["family_id"],
                "stimulus_id": st["stimulus_id"],
                "domain": st["domain"],
                "relation_category": st["relation_category"],
                "is_genuine_reinstatement": st["is_genuine_reinstatement"],
                "is_underdetermined": st["is_underdetermined"],
                "slot_id": slot_id,
                "model_id": model_id,
                "provider": provider,
                "reasoning_config": reasoning_effort,
                "split": "rr_calm_v1_0",
                "view": st["view"],
                "prompt_id": st["prompt_id"],
                "presentation_order": st["presentation_order"],
                "condition": st["condition"],
                "uptake_condition": st["uptake_condition"],
                "input_sha256": st["packet_sha256"],
                "request_sha256": req_sha,
                "prompt": prompt,
            }
        )
    return trials, q0_text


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


def call_deepseek(prompt: str, key: str, model_id: str, reasoning_effort: str, max_tokens: int, timeout: int) -> dict:
    payload: dict[str, object] = {
        "model": model_id,
        "messages": [{"role": "user", "content": prompt}],
        "max_tokens": max_tokens,
        "reasoning_effort": reasoning_effort,
    }
    retries: list[str] = []
    for attempt in range(1, HTTP_MAX_ATTEMPTS + 1):
        try:
            response = httpx.post(
                f"{DEEPSEEK_BASE_URL}/chat/completions",
                headers={"Authorization": f"Bearer {key}"},
                json=payload,
                timeout=timeout,
                follow_redirects=False,
                trust_env=False,
            )
        except httpx.TimeoutException:
            reason = "timeout"
        except httpx.TransportError:
            reason = "transport_error"
        except httpx.HTTPError:
            return {"error": "http_request_error", "retries": retries, "attempts": attempt}
        else:
            status = response.status_code
            if 200 <= status < 300:
                try:
                    data = response.json()
                    choice = data["choices"][0]
                    msg = choice["message"]
                    content = msg.get("content")
                    reasoning = msg.get("reasoning_content")
                    usage = data.get("usage")
                    finish = choice.get("finish_reason")
                    if not all(isinstance(v, str) or v is None for v in (content, reasoning, finish)):
                        raise TypeError
                    if usage is not None and not isinstance(usage, dict):
                        raise TypeError
                    json.dumps(usage, allow_nan=False)
                except (ValueError, TypeError, AttributeError, KeyError, IndexError):
                    return {"error": "invalid_http_response", "retries": retries, "attempts": attempt}
                return {
                    "text": content,
                    "reasoning": reasoning,
                    "usage": usage,
                    "finish_reason": finish,
                    "error": None,
                    "retries": retries,
                    "attempts": attempt,
                }
            reason = f"http_{status}"
            if status != 429 and not 500 <= status < 600:
                return {"error": reason, "retries": retries, "attempts": attempt}
        if attempt == HTTP_MAX_ATTEMPTS:
            return {"error": reason, "retries": retries, "attempts": attempt}
        retries.append(reason)
        delay = 4 * (2 ** (attempt - 1)) if reason == "http_429" else 2 ** (attempt - 1)
        time.sleep(delay)
    return {"error": "unreachable", "retries": retries, "attempts": HTTP_MAX_ATTEMPTS}


def run_one(trial: dict, key: str, max_tokens: int, timeout: int, run_id: str, privacy: PrivacyCheck) -> dict:
    provider = trial["provider"]
    if provider == "openai_direct_api":
        reply = chat_completion(
            provider="openai_direct_api",
            model=trial["model_id"],
            prompt=trial["prompt"],
            key=key,
            max_tokens=max_tokens,
            timeout=timeout,
            reasoning_effort=trial["reasoning_config"],
        )
        text = reply.text
        raw_usage = reply.usage
        raw_reasoning = reply.reasoning
        error_reason = reply.error
        finish_reason = reply.finish_reason
        retries = list(reply.retries)
        attempts = reply.attempts
    elif provider == "deepseek_direct_api":
        ds_reply = call_deepseek(
            prompt=trial["prompt"],
            key=key,
            model_id=trial["model_id"],
            reasoning_effort=trial["reasoning_config"],
            max_tokens=max_tokens,
            timeout=timeout,
        )
        text = ds_reply.get("text")
        raw_usage = ds_reply.get("usage")
        raw_reasoning = ds_reply.get("reasoning")
        error_reason = ds_reply.get("error")
        finish_reason = ds_reply.get("finish_reason")
        retries = list(ds_reply.get("retries", []))
        attempts = ds_reply.get("attempts", 1)
    else:
        raise ValueError(f"Unsupported provider: {provider}")

    usage = None if privacy.blocked(raw_usage) else raw_usage
    reasoning = None if privacy.blocked(raw_reasoning) else raw_reasoning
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
        "domain": trial["domain"],
        "relation_category": trial["relation_category"],
        "is_genuine_reinstatement": trial["is_genuine_reinstatement"],
        "is_underdetermined": trial["is_underdetermined"],
        "slot_id": trial["slot_id"],
        "model_id": trial["model_id"],
        "provider": provider,
        "reasoning_config": trial["reasoning_config"],
        "split": trial["split"],
        "view": trial["view"],
        "prompt_id": trial["prompt_id"],
        "presentation_order": trial["presentation_order"],
        "condition": trial["condition"],
        "uptake_condition": trial["uptake_condition"],
        "request_sha256": trial["request_sha256"],
        "input_sha256": trial["input_sha256"],
        "raw_response": text,
        "token_usage": usage,
        "execution_status": status,
        "substantive": substantive,
        "retry_reason": error_reason,
        "finish_reason": finish_reason,
        "retries": retries,
        "attempts": attempts,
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
    by_cond = Counter(r["condition"] for r in latest_by_id.values() if r["execution_status"] == "completed")
    by_finish = Counter(r.get("finish_reason") for r in latest_by_id.values() if r["execution_status"] == "completed")
    return {
        "run_id": run_id,
        "benchmark": "rr-calm-v1.0",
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
        "completed_by_condition": dict(sorted(by_cond.items())),
        "finish_reasons": dict(sorted((str(k), v) for k, v in by_finish.items())),
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Run rr-calm-v1.0 on OpenAI or DeepSeek Direct API.")
    ap.add_argument("--provider", choices=("openai_direct_api", "deepseek_direct_api"), required=True)
    ap.add_argument("--model-id", required=True)
    ap.add_argument("--slot-id", required=True)
    ap.add_argument("--reasoning-effort", required=True)
    ap.add_argument("--out-dir", type=Path, required=True)
    ap.add_argument("--run-id", required=True)
    ap.add_argument("--workers", type=positive_int, default=6)
    ap.add_argument("--max-tokens", type=positive_int, default=16384)
    ap.add_argument("--timeout", type=positive_int, default=300)
    ap.add_argument("--resume", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    trials, q0_text = build_trials(args.provider, args.model_id, args.slot_id, args.reasoning_effort)
    if args.dry_run:
        print(
            f"[DRY-RUN] provider={args.provider} model={args.model_id} slot={args.slot_id} "
            f"reasoning_effort={args.reasoning_effort} max_tokens={args.max_tokens} trials={len(trials)} "
            f"conds={dict(Counter(t['condition'] for t in trials))}"
        )
        print("  sample_head:", repr(trials[0]["prompt"][:120]))
        print("  sample_tail:", repr(trials[0]["prompt"][-160:]))
        return 0

    env_var = "OPENAI_API_KEY" if args.provider == "openai_direct_api" else "DEEPSEEK_API_KEY"
    key = load_env_key(env_var)
    if not key:
        raise RuntimeError(f"Missing API key env var: {env_var}")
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
        "benchmark": "rr-calm-v1.0",
        "view": "v1_delimited",
        "prompt_q0": q0_text,
        "slot_id": args.slot_id,
        "model_id": args.model_id,
        "provider": args.provider,
        "reasoning_config": args.reasoning_effort,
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
        f"[START] run_id={args.run_id} pid={os.getpid()} provider={args.provider} model={args.model_id} "
        f"total={len(trials)} resume_done={len(done_ids)} pending={len(pending)}",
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
                            "domain": trial["domain"],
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
                            "condition": trial["condition"],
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
                    if completed_now % 6 == 0 or completed_now == len(pending):
                        status = build_status(args.run_id, len(trials), results_path, run_started_at)
                        write_json(status_path, status)
                        print(
                            f"[PROGRESS] {status['completed']}/{len(trials)} completed "
                            f"(errors={status['technical_error']}, empty={status['empty_response']})",
                            flush=True,
                        )
    else:
        write_json(status_path, build_status(args.run_id, len(trials), results_path, run_started_at))

    final_status = build_status(args.run_id, len(trials), results_path, run_started_at)
    write_json(status_path, final_status)
    print(f"[DONE] completed={final_status['completed']}/{len(trials)} finish_reasons={final_status['finish_reasons']}", flush=True)
    return 0 if final_status["completed"] == len(trials) else 1


if __name__ == "__main__":
    raise SystemExit(main())
