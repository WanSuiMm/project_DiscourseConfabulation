"""Execute or validate the frozen Protocol v1.0 subject-model plan."""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path

from execution_support import (
    HTTP_MAX_ATTEMPTS, HTTP_ROUTES, TASKS, TRIAL_VALIDATOR, ExecutionError, FrozenInputs, PrivacyCheck, Reply,
    chat_completion, exclusive_jsonl, load_env_key, positive_int, read_json, require_valid, safe_project_path,
    write_json,
)
from generate_run_plan import BENCH_DIR, PROTO_DIR, load_jsonl

DEFAULT_PLAN = BENCH_DIR / "splits" / "RUN_PLAN_FULL_60.jsonl"
CODEX_PROVIDER = "openai_codex_cli"
OPENCODE_PROVIDER = "opencode_go_cli"
ANTIGRAVITY_PROVIDER = "antigravity_workflow_agent"
ALLOWED_REGISTRY_STATUSES = {
    "LOCKED_8_MODEL_MATRIX__4_VERIFIED_LIVE",
    "LOCKED_8_MODEL_MATRIX__5_VERIFIED_LIVE",
    "LOCKED_8_MODEL_MATRIX__6_VERIFIED_LIVE",
    "LOCKED_8_MODEL_MATRIX__ALL_8_VERIFIED_LIVE",
}
ALLOWED_ENDPOINT_STATUSES = {
    "VERIFIED_CONNECTIVITY_PING",
    "PENDING_SMOKE_CHECK",
    "PENDING_KEY_RENEWAL",
    "PENDING_INTERFACE_VERIFICATION",
}
MODEL_FIELDS = ("model_id", "provider", "reasoning_config")
MODEL_MANIFEST_FIELDS = ("slot_id", "model_family", *MODEL_FIELDS, "base_url", "api_key_env", "endpoint_verification_status")
RESULT_FIELDS = (*TRIAL_VALIDATOR.schema["required"], "slot_id", "packet_path")
RUN_ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,95}")


def locked_models() -> dict:
    registry = read_json(PROTO_DIR / "MODEL_REGISTRY.json")
    models = {model["slot_id"]: model for model in registry["primary_models"]}
    if (registry["status"] not in ALLOWED_REGISTRY_STATUSES or len(models) != 8
            or len({model["model_family"] for model in models.values()}) != 6):
        raise ExecutionError("primary_registry_not_locked")
    for model in models.values():
        provider = model["provider"]
        if model["endpoint_verification_status"] not in ALLOWED_ENDPOINT_STATUSES:
            raise ExecutionError("unrecognized_endpoint_status")
        if provider in HTTP_ROUTES and HTTP_ROUTES.get(provider) != (model.get("base_url"), model.get("api_key_env")):
            raise ExecutionError("unrecognized_primary_endpoint")
    return models


def resolve_opencode() -> str | None:
    """Resolve opencode CLI binary for OpenCode slots."""
    return shutil.which("opencode") or shutil.which("opencode.exe") or shutil.which("opencode.cmd")


def opencode_completion(executable: str, trial: dict, prompt: str, timeout: int) -> Reply:
    import time

    env = os.environ.copy()
    if oc_key := load_env_key("OPENCODE_GO_API_KEY"):
        env["OPENCODE_GO_API_KEY"] = oc_key
        env["OPENCODE_CONFIG_CONTENT"] = json.dumps({
            "provider": {"opencode-go": {"options": {"apiKey": oc_key}}},
        })
    retries: list[str] = []
    max_attempts = 3
    for attempt in range(1, max_attempts + 1):
        try:
            with tempfile.TemporaryDirectory() as temp_dir:
                command = [executable, "run", "--pure", "--dir", temp_dir, "-m", trial["model_id"], prompt]
                process = subprocess.run(
                    command, cwd=temp_dir, stdin=subprocess.DEVNULL, capture_output=True,
                    env=env, timeout=timeout, check=False,
                )
                if process.returncode == 0:
                    text = process.stdout.decode("utf-8").strip()
                    return Reply(text=text, retries=tuple(retries), attempts=attempt)
                reason = "opencode_nonzero_exit"
        except subprocess.TimeoutExpired:
            reason = "opencode_timeout"
        except UnicodeError:
            return Reply(error="opencode_invalid_utf8", retries=tuple(retries), attempts=attempt)
        except OSError:
            return Reply(error="opencode_process_error", retries=tuple(retries), attempts=attempt)
        if attempt == max_attempts:
            return Reply(error=reason, retries=tuple(retries), attempts=attempt)
        retries.append(reason)
        time.sleep(2 ** (attempt - 1))
    return Reply(error="opencode_nonzero_exit", retries=tuple(retries), attempts=max_attempts)


def resolve_codex() -> tuple[str | None, str | None]:
    """Check the launcher offline, falling back to the installed native npm binary."""
    launchers = [shutil.which("codex.cmd"), shutil.which("codex")]
    if appdata := os.environ.get("APPDATA"):
        launchers.append(str(Path(appdata) / "npm" / "codex.cmd"))
    if os.name == "nt":
        launchers.append(shutil.which("codex.exe"))
        for launcher in tuple(launchers):
            if launcher and Path(launcher).suffix.lower() == ".cmd":
                packages = Path(launcher).parent / "node_modules" / "@openai" / "codex"
                launchers.extend(str(binary) for binary in packages.glob(
                    "node_modules/@openai/codex-win32-*/vendor/*/bin/codex.exe",
                ))
    for launcher in dict.fromkeys(filter(None, launchers)):
        try:
            probe = subprocess.run([launcher, "--version"], capture_output=True, encoding="utf-8", timeout=5)
        except (OSError, UnicodeError, subprocess.TimeoutExpired):
            continue
        version = re.fullmatch(r"codex-cli ([0-9]+\.[0-9]+\.[0-9]+(?:[-+][A-Za-z0-9.-]+)?)", probe.stdout.strip())
        if probe.returncode == 0 and version:
            return launcher, version[1]
    return None, None


def parse_codex_events(output: str) -> Reply:
    final_text = None
    usage = None
    completed = 0
    failed = False
    error_event = False
    saw_tool = False
    for line in output.split("\n"):
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if not isinstance(event, dict):
            continue
        kind = event.get("type")
        if kind == "turn.completed":
            completed += 1
            usage = event.get("usage")
        elif kind == "turn.failed":
            failed = True
        elif kind == "error":
            error_event = True
        elif kind in ("item.started", "item.updated", "item.completed", "agent_message"):
            item = event if kind == "agent_message" else event.get("item")
            if not isinstance(item, dict):
                continue
            if item.get("type") not in ("agent_message", "reasoning"):
                saw_tool = True
            elif item.get("type") == "agent_message" and kind in ("item.completed", "agent_message"):
                text = item.get("text", item.get("message"))
                if isinstance(text, str) and item.get("phase") not in ("commentary", "analysis"):
                    final_text = text
    if saw_tool:
        return Reply(error="codex_non_text_item")
    if failed or (error_event and not completed):
        return Reply(error="codex_turn_failed")
    if completed > 1:
        return Reply(error="codex_multiple_turns")
    if isinstance(usage, dict):
        try:
            json.dumps(usage, allow_nan=False)
        except ValueError:
            usage = None
    return Reply(text=final_text, usage=usage if isinstance(usage, dict) else None)


def codex_completion(executable: str, trial: dict, prompt: str, timeout: int) -> Reply:
    try:
        with tempfile.TemporaryDirectory() as temp_dir:
            command = [
                executable, "exec", "-C", temp_dir, "--skip-git-repo-check", "--ephemeral", "--sandbox", "read-only",
                "--ignore-user-config", "--ignore-rules", "-m", trial["model_id"],
                "-c", f'model_reasoning_effort="{trial["reasoning_config"]}"',
                "-c", 'web_search="disabled"', "-c", "mcp_servers={}", "-c", "project_doc_max_bytes=0",
                "--disable", "shell_tool", "--disable", "memories", "--disable", "plugins", "--disable", "remote_plugin",
                "--disable", "multi_agent", "--disable", "multi_agent_v2", "--json", "-",
            ]
            # Binary stdin keeps the UTF-8 prompt bytes identical on Windows and Unix.
            process = subprocess.run(command, cwd=temp_dir, input=prompt.encode("utf-8"),
                                     capture_output=True, timeout=timeout, check=False)
            if process.returncode == 0:
                return parse_codex_events(process.stdout.decode("utf-8"))
    except subprocess.TimeoutExpired:
        return Reply(error="codex_timeout")
    except UnicodeError:
        return Reply(error="codex_invalid_utf8")
    except OSError:
        return Reply(error="codex_process_error")
    return Reply(error="codex_nonzero_exit")


def select_trials(rows: list[dict], models: dict, args: argparse.Namespace) -> list[dict]:
    slots = {item.strip() for item in args.slots.split(",")} if args.slots else set(models)
    tasks = {item.strip() for item in args.tasks.split(",")} if args.tasks else set(TASKS)
    if not slots <= set(models) or not tasks <= set(TASKS):
        raise ExecutionError("unknown_slot_or_task_filter")
    if any(not isinstance(row, dict) for row in rows):
        raise ExecutionError("invalid_plan_row")
    if any(not isinstance(row.get(key), str) for row in rows for key in ("slot_id", "task")):
        raise ExecutionError("missing_plan_slot_or_task")
    if any(row["task"] not in TASKS or ((not args.slots or row["slot_id"] in slots) and row["slot_id"] not in models) for row in rows):
        raise ExecutionError("unknown_slot_or_task_in_plan")
    by_slot = Counter()
    selected = []
    for row in rows:
        slot = row["slot_id"]
        if slot not in slots or row["task"] not in tasks:
            continue
        if args.limit_per_slot and by_slot[slot] == args.limit_per_slot:
            continue
        selected.append(row)
        by_slot[slot] += 1
        if args.limit and len(selected) == args.limit:
            break
    if not selected:
        raise ExecutionError("no_trials_selected")
    return selected


def validate_plan(rows: list[dict], models: dict, inputs: FrozenInputs, privacy: PrivacyCheck) -> None:
    trial_ids = set()
    for index, trial in enumerate(rows, 1):
        try:
            require_valid(TRIAL_VALIDATOR, trial, "invalid_trial_schema")
            if trial["execution_status"] != "planned" or "packet_path" not in trial:
                raise ExecutionError("expected_planned_trial_with_packet_path")
            model = models[trial["slot_id"]]
            if any(trial[field] != model[field] for field in MODEL_FIELDS):
                raise ExecutionError("trial_model_does_not_match_locked_slot")
            if privacy.blocked([trial[field] for field in RESULT_FIELDS]):
                raise ExecutionError("private_value_in_plan_record")
            if trial["trial_id"] in trial_ids:
                raise ExecutionError("duplicate_trial_id")
            inputs.rebuild(trial)
        except ExecutionError as exc:
            raise ExecutionError(f"selected_trial_{index}: {exc}") from None
        trial_ids.add(trial["trial_id"])


def execute_trial(trial: dict, run_id: str, inputs: FrozenInputs, privacy: PrivacyCheck,
                  executable: str | None, opencode_exe: str | None, keys: dict, args: argparse.Namespace) -> dict:
    record = {field: trial[field] for field in RESULT_FIELDS}
    if "candidate_mapping" in trial:
        record["candidate_mapping"] = trial["candidate_mapping"]
    try:
        prompt, _ = inputs.rebuild(trial)
    except ExecutionError as exc:
        reply = Reply(error=str(exc), attempts=0)
    else:
        provider = trial["provider"]
        if provider == CODEX_PROVIDER:
            reply = codex_completion(executable, trial, prompt, args.timeout)
        elif provider == OPENCODE_PROVIDER:
            reply = opencode_completion(opencode_exe, trial, prompt, args.timeout)
        else:
            reply = chat_completion(
                provider, trial["model_id"], prompt, keys[provider], args.max_tokens, args.timeout,
                reasoning_effort=trial["reasoning_config"],
            )

    response = reply.text
    error = reply.error
    if privacy.blocked(response):
        response = None
        error = "private_value_in_response"
    substantive = not error and bool(response and response.strip())
    status = "technical_error" if error else "completed" if substantive else "empty_response"
    record.update(
        run_id=run_id, execution_status=status, substantive=substantive, raw_response=response,
        token_usage=reply.usage, auxiliary_reasoning=reply.reasoning, finish_reason=reply.finish_reason,
        error_reason=error, retry_reason=",".join(reply.retries) or None, request_attempts=reply.attempts,
    )
    for field in ("token_usage", "auxiliary_reasoning", "finish_reason"):
        if privacy.blocked(record[field]):
            record[field] = None
            record.setdefault("private_fields_omitted", []).append(field)
    require_valid(TRIAL_VALIDATOR, record, "invalid_execution_result_schema")
    return record


def is_completed(row: dict) -> bool:
    return row["execution_status"] == "completed" and row["substantive"] is True


def run_live(args: argparse.Namespace, rows: list[dict], plan_hash: str, models: dict, inputs: FrozenInputs,
             privacy: PrivacyCheck, executable: str | None, cli_version: str | None,
             opencode_exe: str | None, keys: dict, availability: dict) -> dict:
    results_path = args.out_dir / "trials_results.jsonl"
    manifest_path = args.out_dir / "RUN_MANIFEST.json"
    args.out_dir.mkdir(parents=True, exist_ok=True)
    with exclusive_jsonl(results_path) as results:
        past = load_jsonl(results_path)
        previous_manifest = read_json(manifest_path) if manifest_path.exists() else {}
        if (past or previous_manifest) and not args.resume:
            raise ExecutionError("output_exists_use_resume")
        for record in past:
            require_valid(TRIAL_VALIDATOR, record, "invalid_prior_trial_result")
        past_run_ids = {record["run_id"] for record in past}
        if previous_manifest:
            past_run_ids.add(previous_manifest["run_id"])
            if previous_manifest["plan_sha256"] != plan_hash or previous_manifest["max_tokens"] != args.max_tokens:
                raise ExecutionError("resume_plan_or_token_budget_mismatch")
        run_id = args.run_id or next(iter(past_run_ids), None) or datetime.now(timezone.utc).strftime("confirmatory_v1_0_%Y%m%dT%H%M%SZ")
        if not RUN_ID.fullmatch(run_id) or privacy.blocked(run_id) or past_run_ids - {run_id}:
            raise ExecutionError("invalid_or_conflicting_run_id")

        selected = {row["trial_id"]: row for row in rows}
        latest = {}
        for record in past:
            trial_id = record["trial_id"]
            if trial_id not in selected:
                continue
            expected = selected[trial_id]
            if any(record[field] != expected[field] for field in (*MODEL_FIELDS, "request_sha256", "input_sha256")):
                raise ExecutionError("resume_result_does_not_match_plan")
            if trial_id not in latest or not is_completed(latest[trial_id]):
                latest[trial_id] = record
        pending = [row for row in rows if row["trial_id"] not in latest or not is_completed(latest[row["trial_id"]])]
        for slot_id in {row["slot_id"] for row in pending}:
            model = models[slot_id]
            if model["provider"] == ANTIGRAVITY_PROVIDER:
                raise ExecutionError(f"use_run_antigravity_gemini_workflow: {slot_id}")
            if (model["endpoint_verification_status"] != "VERIFIED_CONNECTIVITY_PING"
                    or not model["model_id"]
                    or model["provider"] not in (CODEX_PROVIDER, OPENCODE_PROVIDER, *HTTP_ROUTES)):
                raise ExecutionError(f"selected_slot_not_verified_live: {slot_id}")
        required = set()
        for provider in {row["provider"] for row in pending}:
            if provider == CODEX_PROVIDER:
                required.add("codex_cli")
            elif provider == OPENCODE_PROVIDER:
                required.add("opencode_cli")
            else:
                required.update(("httpx", HTTP_ROUTES[provider][1]))
        if missing := ",".join(name for name in sorted(required) if not availability[name]):
            raise ExecutionError(f"missing_runtime_dependencies: {missing}")

        if not previous_manifest:
            write_json(manifest_path, {
                "protocol_version": "v1.0", "run_id": run_id,
                "plan": safe_project_path(args.plan, privacy), "plan_sha256": plan_hash,
                "results_file": results_path.name, "summary_file": "EXECUTION_SUMMARY.json",
                "registry": "protocol/v1.0/MODEL_REGISTRY.json",
                "primary_models": [{key: model[key] for key in MODEL_MANIFEST_FIELDS if key in model} for model in models.values()],
                "max_tokens": args.max_tokens, "timeout_seconds": args.timeout, "http_max_attempts": HTTP_MAX_ATTEMPTS,
                "http_concurrency": args.concurrency, "codex_concurrency": args.codex_concurrency,
                "codex_cli_version": cli_version, "created_utc": datetime.now(timezone.utc).isoformat(),
            })

        def execute_and_save(trial: dict) -> dict:
            record = execute_trial(trial, run_id, inputs, privacy, executable, opencode_exe, keys, args)
            results.append(record)
            return record

        dispatch_attempts = 0
        with ThreadPoolExecutor(args.concurrency) as http_pool, ThreadPoolExecutor(args.codex_concurrency) as codex_pool:
            jobs = []
            try:
                for trial in pending:
                    pool = codex_pool if trial["provider"] == CODEX_PROVIDER else http_pool
                    jobs.append(pool.submit(execute_and_save, trial))
                for job in as_completed(jobs):
                    record = job.result()
                    latest[record["trial_id"]] = record
                    dispatch_attempts += record["request_attempts"]
            except BaseException:
                for job in jobs:
                    job.cancel()
                raise

        summary = {
            "dry_run": False, "run_id": run_id, "selected_trials": len(rows), "attempted_trials": len(pending),
            "skipped_completed": len(rows) - len(pending), "dispatch_attempts": dispatch_attempts,
            "execution_status_counts": dict(Counter(row["execution_status"] for row in latest.values())),
            "completed_substantive": sum(is_completed(row) for row in latest.values()),
        }
        write_json(args.out_dir / "EXECUTION_SUMMARY.json", summary)
    return summary


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plan", type=Path, default=DEFAULT_PLAN)
    parser.add_argument("--out-dir", type=Path, help="Required for execution. Dry runs write no output files.")
    parser.add_argument("--run-id")
    parser.add_argument("--slots", help="Comma-separated slot IDs")
    parser.add_argument("--tasks", help="Comma-separated task IDs")
    caps = parser.add_mutually_exclusive_group()
    caps.add_argument("--limit", type=positive_int, help="Total selection cap before resume skips")
    caps.add_argument("--limit-per-slot", type=positive_int, help="Selection cap per slot before resume skips")
    parser.add_argument("--concurrency", type=positive_int, default=8, help="Shared HTTP concurrency")
    parser.add_argument("--codex-concurrency", type=positive_int, default=1)
    parser.add_argument("--max-tokens", type=positive_int, default=4096, help="Max completion tokens for HTTP requests")
    parser.add_argument("--timeout", type=positive_int, default=180, help="Timeout in seconds per dispatch attempt")
    parser.add_argument("--resume", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    if not args.dry_run and args.out_dir is None:
        parser.error("--out-dir is required for execution")

    models = locked_models()
    inputs, privacy = FrozenInputs(), PrivacyCheck()
    plan_bytes = args.plan.read_bytes()
    rows = select_trials([json.loads(line) for line in plan_bytes.splitlines() if line.strip()], models, args)
    validate_plan(rows, models, inputs, privacy)
    providers = {row["provider"] for row in rows}
    availability = {}
    keys = {}
    cli, cli_version = None, None
    opencode_exe = None
    if CODEX_PROVIDER in providers:
        cli, cli_version = resolve_codex()
        availability["codex_cli"] = cli is not None
    if OPENCODE_PROVIDER in providers:
        opencode_exe = resolve_opencode()
        availability["opencode_cli"] = opencode_exe is not None
    for provider, (_, env_name) in HTTP_ROUTES.items():
        if provider in providers:
            keys[provider] = load_env_key(env_name)
            availability[env_name] = bool(keys[provider])
            availability["httpx"] = importlib.util.find_spec("httpx") is not None

    if args.dry_run:
        summary = {
            "dry_run": True, "live_api_calls": 0, "selected_trials": len(rows), "verified_request_and_packet_hashes": len(rows),
            "schema_validated_trials": len(rows), "by_task": dict(Counter(row["task"] for row in rows)),
            "by_slot": dict(Counter(row["slot_id"] for row in rows)), "availability": availability,
            "codex_cli_version": cli_version,
        }
    else:
        summary = run_live(args, rows, hashlib.sha256(plan_bytes).hexdigest(), models, inputs,
                           privacy, cli, cli_version, opencode_exe, keys, availability)
    print(json.dumps(summary, separators=(",", ":")))
    return int(not args.dry_run and summary["completed_substantive"] != len(rows))


if __name__ == "__main__":
    try:
        sys.exit(main())
    except ExecutionError as exc:
        sys.exit(str(exc))
    except (OSError, ValueError, KeyError, TypeError):
        sys.exit("Unable to load or write valid execution data.")
    except KeyboardInterrupt:
        sys.exit(130)
    except Exception as exc:
        sys.exit(f"Unexpected execution error ({type(exc).__name__}).")
