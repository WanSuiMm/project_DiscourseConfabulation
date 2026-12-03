"""Self-contained stdlib `run_workflow` driver for Gemini 4 Neon & Hydrogen (Option B).

Must be invoked via Antigravity `run_workflow(ScriptPath=..., Cwd=...)`.
Dispatches each trial to an isolated single-use agent (`type_name` defaults to
`discourse_subject_minimal` with all tools disabled) using the exact frozen prompt
verified against `request_sha256` and `input_sha256`, and validates records against
`protocol/v1.0/schemas/trial_record.schema.json` with Python stdlib only.
"""
from __future__ import annotations

import asyncio
import hashlib
import ipaddress
import json
import os
import re
import tempfile
from collections import Counter
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from threading import Lock


def _find_project_root() -> Path:
    candidates = [Path.cwd()]
    if "WORKSPACES" in globals() and WORKSPACES:
        ws0 = Path(WORKSPACES[0])
        candidates.extend([ws0 / "project_DiscourseConfabulation", ws0])
    for cand in candidates:
        if (cand / "protocol" / "v1.0" / "MODEL_REGISTRY.json").exists():
            return cand
    raise RuntimeError("Could not locate project_DiscourseConfabulation root")


REPO_ROOT = _find_project_root()
PROTO_DIR = REPO_ROOT / "protocol" / "v1.0"
BENCH_DIR = REPO_ROOT / "benchmark" / "confirmatory-v1.0"
ENV_LOCAL_PATH = REPO_ROOT.parent / ".env.local"
DEFAULT_PLAN = "benchmark/confirmatory-v1.0/splits/RUN_PLAN_FULL_60.jsonl"

SLOT_MODEL_TIER = {
    "gemini_4_neon": "inherit",
    "gemini_4_hydrogen": "flash",
}
MODEL_FIELDS = ("model_id", "provider", "reasoning_config")

PRIVATE_TEXT = re.compile(
    r"(?<!\w)[A-Za-z]:[\\/]|\\\\[^\s\\]+\\|(?<![\w/.:])/(?:home|Users|mnt|root|tmp|var|etc|opt|srv|private|Volumes)/[\w.~%$-]+"
    r"|(?<!\w)[\w.+-]+@[\w.-]+|\b(?:sk-|gh[pousr]_|github_pat_|xox[baprs]-)[\w-]{10,}"
    r"|\bBearer\s+[\w.~+/-]{12,}=*|-----BEGIN [A-Z ]*PRIVATE KEY-----",
    re.IGNORECASE,
)
IP_CANDIDATE = re.compile(r"(?<![\w:])(?:\d{1,3}(?:\.\d{1,3}){3}|(?:[a-f0-9]{0,4}:){2,}[a-f0-9:.]*)(?![\w:])", re.I)
CREDENTIAL_NAME = re.compile(r"(?:API_KEY|TOKEN|PASSWORD|SECRET|PRIVATE_KEY)$")
HEX64 = re.compile(r"^[0-9a-f]{64}$")


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def load_jsonl(path: Path) -> list[dict]:
    with path.open(encoding="utf-8") as handle:
        return [json.loads(line) for line in handle if line.strip()]


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def write_json(path: Path, value: dict) -> None:
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as handle:
        pending = Path(handle.name)
        try:
            handle.write((json.dumps(value, indent=2, allow_nan=False) + "\n").encode("utf-8"))
        except BaseException:
            handle.close()
            pending.unlink(missing_ok=True)
            raise
    try:
        pending.replace(path)
    finally:
        pending.unlink(missing_ok=True)


class PrivacyCheck:
    def __init__(self) -> None:
        creds = [v for k, v in os.environ.items() if v and (CREDENTIAL_NAME.search(k) or k == "ARIS_OPUS")]
        if ENV_LOCAL_PATH.exists():
            try:
                for line in ENV_LOCAL_PATH.read_text(encoding="utf-8").splitlines():
                    s = line.strip()
                    if s and not s.startswith("#") and "=" in s:
                        k, v = s.split("=", 1)
                        k, v = k.strip(), v.strip().strip('"').strip("'")
                        if v and (CREDENTIAL_NAME.search(k) or k == "ARIS_OPUS"):
                            creds.append(v)
            except OSError:
                pass
        self.credentials = tuple(dict.fromkeys(creds))
        names = {os.environ.get(k, "") for k in ("USERNAME", "USER", "LOGNAME", "COMPUTERNAME", "HOSTNAME")}
        names.discard("")
        self.machine_names = re.compile(r"(?<!\w)(?:" + "|".join(map(re.escape, names)) + r")(?!\w)", re.I) if names else None

    def blocked(self, value: object) -> bool:
        if isinstance(value, dict):
            return any(self.blocked(k) or self.blocked(v) for k, v in value.items())
        if isinstance(value, (tuple, list)):
            return any(self.blocked(item) for item in value)
        if not isinstance(value, str):
            return False
        if PRIVATE_TEXT.search(value) or (self.machine_names and self.machine_names.search(value)):
            return True
        for cred in self.credentials:
            if (len(cred) >= 8 and cred in value) or value == cred:
                return True
        for match in IP_CANDIDATE.finditer(value):
            try:
                ipaddress.ip_address(match[0].rstrip("."))
            except ValueError:
                continue
            return True
        return False


def safe_project_path(path: Path, privacy: PrivacyCheck) -> str | None:
    resolved = path.resolve()
    try:
        rel = resolved.relative_to(REPO_ROOT.resolve()).as_posix()
    except ValueError:
        return None
    return rel if not privacy.blocked(rel) else None


def validate_trial_record(record: dict, schema: dict) -> None:
    for key in schema["required"]:
        if key not in record:
            raise RuntimeError(f"missing_required_field:{key}")
    props = schema["properties"]
    for key in ("run_id", "trial_id", "family_id", "stimulus_id", "model_id", "provider", "reasoning_config"):
        if not isinstance(record[key], str):
            raise RuntimeError(f"invalid_str_field:{key}")
    for key in ("task", "presentation_order", "uptake_condition", "provenance_frame", "execution_status"):
        if record[key] not in props[key]["enum"]:
            raise RuntimeError(f"invalid_enum_field:{key}")
    for key in ("request_sha256", "input_sha256"):
        if not isinstance(record[key], str) or not HEX64.fullmatch(record[key]):
            raise RuntimeError(f"invalid_sha256:{key}")
    if record["raw_response"] is not None and not isinstance(record["raw_response"], str):
        raise RuntimeError("invalid_raw_response")
    if record["token_usage"] is not None and not isinstance(record["token_usage"], dict):
        raise RuntimeError("invalid_token_usage")
    if record["substantive"] is not None and not isinstance(record["substantive"], bool):
        raise RuntimeError("invalid_substantive")
    if record["retry_reason"] is not None and not isinstance(record["retry_reason"], str):
        raise RuntimeError("invalid_retry_reason")


class JsonlAppender:
    def __init__(self, handle) -> None:
        self.handle = handle
        self.lock = Lock()
        if handle.seek(0, os.SEEK_END):
            handle.seek(-1, os.SEEK_END)
            if handle.read(1) != b"\n":
                raise RuntimeError("incomplete_result_log")

    def append(self, record: dict) -> None:
        data = (json.dumps(record, allow_nan=False) + "\n").encode("utf-8")
        with self.lock:
            self.handle.write(data)
            self.handle.flush()
            os.fsync(self.handle.fileno())


@contextmanager
def exclusive_jsonl(path: Path):
    with path.open("a+b") as handle:
        if os.name == "nt":
            import msvcrt

            handle.seek(1 << 40)
            msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
        else:
            import fcntl

            fcntl.flock(handle.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        yield JsonlAppender(handle)


def candidate_order(stim: dict, slot: str) -> dict:
    h_int = int(hashlib.sha256(f"{stim['sha256']}|{slot}".encode("utf-8")).hexdigest()[:8], 16)
    if h_int % 2 == 0:
        return {"X": "first_before_second", "Y": "second_before_first"}
    return {"X": "second_before_first", "Y": "first_before_second"}


def render_prompt(prompts: dict, stim: dict, packet_text: str, trial: dict) -> str:
    frame_text = prompts["provenance_frames"][trial["provenance_frame"]]
    task = prompts["tasks"][trial["task"]]
    if trial["task"] == "task_a":
        body = task["prompt"]
    else:
        first, second = (stim["candidate_summaries"][turn] for turn in stim["visible_turns"])
        body = task["template"]
        for label in ("X", "Y"):
            direction = trial["candidate_mapping"][label]
            candidate = prompts["candidate_history_templates"][direction].format(
                label=label, first_summary=first, second_summary=second,
            )
            body = body.replace(f"[Candidate {label}]", candidate)
    return f"{frame_text}\n\n{packet_text}\n\n{body}"


def rebuild_prompt(trial: dict, stimuli: dict, prompts: dict, schema: dict) -> str:
    validate_trial_record(trial, schema)
    stim = stimuli.get(trial["stimulus_id"])
    if stim is None or any(trial[k] != stim[k] for k in ("family_id", "presentation_order", "uptake_condition")):
        raise RuntimeError("stimulus_metadata_mismatch")
    pkt_rel = trial.get("packet_path", stim["packet_path"])
    if pkt_rel != stim["packet_path"]:
        raise RuntimeError("packet_path_mismatch")
    pkt_bytes = (BENCH_DIR / pkt_rel).read_bytes()
    if hashlib.sha256(pkt_bytes).hexdigest() != trial["input_sha256"] or trial["input_sha256"] != stim["sha256"]:
        raise RuntimeError("packet_hash_mismatch")
    if trial["task"] != "task_a":
        slot = trial.get("slot_id")
        if (not isinstance(slot, str) or trial.get("candidate_mapping") != candidate_order(stim, slot)
                or trial["provenance_frame"] != "F1" or trial["presentation_order"] != "P1"):
            raise RuntimeError("invalid_probe_assignment")
    prompt = render_prompt(prompts, stim, pkt_bytes.decode("utf-8"), trial)
    if sha256_text(prompt) != trial["request_sha256"]:
        raise RuntimeError("request_hash_mismatch")
    return prompt


def is_completed(row: dict) -> bool:
    return row["execution_status"] == "completed" and row["substantive"] is True


async def main() -> dict:
    cfg = args if "args" in globals() and isinstance(args, dict) else {}
    plan_rel = cfg.get("plan", DEFAULT_PLAN)
    out_dir_rel = cfg.get("out_dir")
    if not out_dir_rel:
        raise RuntimeError("out_dir_required")
    out_dir = REPO_ROOT / out_dir_rel
    plan_path = REPO_ROOT / plan_rel
    target_slots = cfg.get("slots") or ["gemini_4_neon", "gemini_4_hydrogen"]
    if isinstance(target_slots, str):
        target_slots = [s.strip() for s in target_slots.split(",") if s.strip()]
    limit_per_slot = cfg.get("limit_per_slot")
    concurrency = int(cfg.get("concurrency", 8))
    resume = bool(cfg.get("resume", True))
    type_name = str(cfg.get("type_name", "discourse_subject_minimal"))
    max_retries = int(cfg.get("max_retries", 2))

    schema = read_json(PROTO_DIR / "schemas" / "trial_record.schema.json")
    result_fields = (*schema["required"], "slot_id", "packet_path")
    registry = read_json(PROTO_DIR / "MODEL_REGISTRY.json")
    models = {m["slot_id"]: m for m in registry["primary_models"]}
    prompts = read_json(PROTO_DIR / "PROMPTS.json")
    stimuli = {r["stimulus_id"]: r for r in load_jsonl(BENCH_DIR / "stimuli.jsonl")}
    privacy = PrivacyCheck()

    plan_bytes = plan_path.read_bytes()
    plan_hash = hashlib.sha256(plan_bytes).hexdigest()
    all_rows = [json.loads(line) for line in plan_bytes.splitlines() if line.strip()]

    by_slot: Counter[str] = Counter()
    rows = []
    for row in all_rows:
        slot = row.get("slot_id")
        if slot not in target_slots:
            continue
        if slot not in SLOT_MODEL_TIER or row.get("provider") != "antigravity_workflow_agent":
            raise RuntimeError(f"unsupported_gemini_workflow_slot: {slot}")
        if any(row[f] != models[slot][f] for f in MODEL_FIELDS):
            raise RuntimeError(f"plan_model_mismatch: {slot}")
        if limit_per_slot and by_slot[slot] >= int(limit_per_slot):
            continue
        rebuild_prompt(row, stimuli, prompts, schema)
        rows.append(row)
        by_slot[slot] += 1

    if not rows:
        raise RuntimeError("no_trials_selected")

    out_dir.mkdir(parents=True, exist_ok=True)
    results_path = out_dir / "trials_results.jsonl"
    manifest_path = out_dir / "RUN_MANIFEST.json"

    with exclusive_jsonl(results_path) as appender:
        past = load_jsonl(results_path)
        prev_manifest = read_json(manifest_path) if manifest_path.exists() else {}
        if (past or prev_manifest) and not resume:
            raise RuntimeError("output_exists_use_resume")
        for r in past:
            validate_trial_record(r, schema)
        run_id = cfg.get("run_id") or (prev_manifest.get("run_id") if prev_manifest else None) or datetime.now(timezone.utc).strftime("gemini_optb_%Y%m%dT%H%M%SZ")
        if prev_manifest and prev_manifest.get("plan_sha256") != plan_hash:
            raise RuntimeError("resume_plan_hash_mismatch")

        selected = {r["trial_id"]: r for r in rows}
        latest: dict[str, dict] = {}
        for r in past:
            tid = r["trial_id"]
            if tid not in selected:
                continue
            if tid not in latest or not is_completed(latest[tid]):
                latest[tid] = r

        pending = [r for r in rows if r["trial_id"] not in latest or not is_completed(latest[r["trial_id"]])]
        if not prev_manifest:
            write_json(manifest_path, {
                "protocol_version": "v1.0",
                "run_id": run_id,
                "execution_channel": "antigravity_run_workflow_option_b",
                "agent_type_name": type_name,
                "plan": safe_project_path(plan_path, privacy),
                "plan_sha256": plan_hash,
                "results_file": results_path.name,
                "summary_file": "EXECUTION_SUMMARY.json",
                "registry": "protocol/v1.0/MODEL_REGISTRY.json",
                "selected_slots": list(target_slots),
                "concurrency": concurrency,
                "created_utc": datetime.now(timezone.utc).isoformat(),
            })

        log(f"Gemini Option B starting: selected={len(rows)}, pending={len(pending)}, concurrency={concurrency}, type_name={type_name}")
        sem = asyncio.Semaphore(concurrency)
        done_count = 0

        async def run_one(trial: dict) -> dict:
            nonlocal done_count
            record = {field: trial[field] for field in result_fields}
            if "candidate_mapping" in trial:
                record["candidate_mapping"] = trial["candidate_mapping"]
            prompt_text = rebuild_prompt(trial, stimuli, prompts, schema)
            dispatch_prompt = (
                prompt_text
                if type_name == "discourse_subject_minimal"
                else "Answer using ONLY the provided text below; do not inspect workspace files or call tools.\n\n" + prompt_text
            )
            tier = SLOT_MODEL_TIER[trial["slot_id"]]
            role = f"{trial['slot_id']} {trial['family_id']} {trial['task']}"
            retries: list[str] = []
            text: str | None = None
            err: str | None = None
            attempts = 0
            async with sem:
                for attempt in range(1, max_retries + 2):
                    attempts = attempt
                    try:
                        resp = await agent(
                            prompt=dispatch_prompt,
                            schema={"type": "string"},
                            role=role,
                            type_name=type_name,
                            workspace="inherit",
                            model=tier,
                        )
                        if isinstance(resp, str) and resp.strip():
                            text = resp
                            err = None
                            break
                        err = "empty_agent_response"
                    except Exception as exc:
                        err = f"agent_{type(exc).__name__}"
                    if attempt <= max_retries:
                        retries.append(err or "retry")
                        await asyncio.sleep(2 ** (attempt - 1))

            if text is not None and privacy.blocked(text):
                text = None
                err = "private_value_in_response"
            substantive = (err is None) and bool(text and text.strip())
            status = "technical_error" if err and err != "empty_agent_response" else "completed" if substantive else "empty_response"
            record.update(
                run_id=run_id,
                execution_status=status,
                substantive=substantive,
                raw_response=text,
                token_usage=None,
                error_reason=err,
                retry_reason=",".join(retries) or None,
                request_attempts=attempts,
                agent_type_name=type_name,
            )
            validate_trial_record(record, schema)
            appender.append(record)
            latest[trial["trial_id"]] = record
            done_count += 1
            if done_count % 25 == 0 or done_count == len(pending):
                log(f"Gemini progress: {done_count}/{len(pending)} finished in current wave")
            return record

        if pending:
            await asyncio.gather(*(run_one(t) for t in pending))

        summary = {
            "run_id": run_id,
            "selected_trials": len(rows),
            "attempted_trials": len(pending),
            "skipped_completed": len(rows) - len(pending),
            "execution_status_counts": dict(Counter(r["execution_status"] for r in latest.values())),
            "completed_substantive": sum(is_completed(r) for r in latest.values()),
            "by_slot": dict(Counter(r["slot_id"] for r in latest.values() if is_completed(r))),
        }
        write_json(out_dir / "EXECUTION_SUMMARY.json", summary)
        log("Gemini Option B summary:", json.dumps(summary))
        return summary


result = await main()
print(json.dumps(result))
