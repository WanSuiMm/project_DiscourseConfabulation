"""Shared offline integrity checks, JSONL output, and single-turn HTTP transport."""
from __future__ import annotations

import argparse
import hashlib
import ipaddress
import json
import os
import re
import tempfile
import time
from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path
from threading import Lock

from jsonschema import Draft202012Validator

from generate_run_plan import BENCH_DIR, PROTO_DIR, REPO_ROOT, candidate_order, load_jsonl, render_prompt, sha256_text

HTTP_ROUTES = {
    "openai_direct_api": ("https://api.openai.com/v1", "OPENAI_API_KEY"),
    "deepseek_direct_api": ("https://api.deepseek.com/v1", "DEEPSEEK_API_KEY"),
    "zhipu_direct_api": ("https://open.bigmodel.cn/api/paas/v4", "ZAI_API_KEY"),
}
ENV_LOCAL_PATH = REPO_ROOT.parent / ".env.local"
HTTP_MAX_ATTEMPTS = 5
TASKS = ("task_a", "task_p", "task_e")


def read_env_local() -> dict[str, str]:
    """Read sibling .env.local key=value pairs strictly in memory without exporting or logging."""
    values: dict[str, str] = {}
    if not ENV_LOCAL_PATH.exists():
        return values
    try:
        lines = ENV_LOCAL_PATH.read_text(encoding="utf-8").splitlines()
    except OSError:
        return values
    for line in lines:
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or "=" not in stripped:
            continue
        k, v = stripped.split("=", 1)
        k = k.strip()
        v = v.strip().strip('"').strip("'")
        if k and v:
            values[k] = v
    return values


def load_env_key(env_name: str) -> str:
    """Resolve an API key from process env first, falling back to sibling .env.local."""
    val = os.environ.get(env_name, "").strip()
    if val:
        return val
    return read_env_local().get(env_name, "").strip()


class ExecutionError(Exception):
    """An error with a fixed, safe-to-report message."""


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def schema_validator(name: str) -> Draft202012Validator:
    return Draft202012Validator(read_json(PROTO_DIR / "schemas" / f"{name}.schema.json"))


TRIAL_VALIDATOR = schema_validator("trial_record")


def require_valid(validator: Draft202012Validator, record: dict, error: str) -> None:
    if not validator.is_valid(record):
        raise ExecutionError(error)


class FrozenInputs:
    def __init__(self) -> None:
        self.prompts = read_json(PROTO_DIR / "PROMPTS.json")
        self.stimuli = {row["stimulus_id"]: row for row in load_jsonl(BENCH_DIR / "stimuli.jsonl")}

    def rebuild(self, trial: dict) -> tuple[str, str]:
        require_valid(TRIAL_VALIDATOR, trial, "invalid_trial_schema")
        stim = self.stimuli.get(trial["stimulus_id"])
        if stim is None or any(trial[key] != stim[key] for key in (
            "family_id", "presentation_order", "uptake_condition",
        )):
            raise ExecutionError("stimulus_metadata_mismatch")
        # Older completed Task A records may use the packet path from the stimulus index.
        packet_path = trial.get("packet_path", stim["packet_path"])
        if packet_path != stim["packet_path"] or not (BENCH_DIR / packet_path).resolve().is_relative_to(BENCH_DIR / "packets"):
            raise ExecutionError("packet_path_mismatch")
        try:
            packet_bytes = (BENCH_DIR / packet_path).read_bytes()
        except OSError:
            raise ExecutionError("packet_unreadable") from None
        if hashlib.sha256(packet_bytes).hexdigest() != trial["input_sha256"] or trial["input_sha256"] != stim["sha256"]:
            raise ExecutionError("packet_hash_mismatch")
        if trial["task"] != "task_a":
            slot = trial.get("slot_id")
            if (not isinstance(slot, str) or trial.get("candidate_mapping") != candidate_order(stim, slot)
                    or trial["provenance_frame"] != "F1" or trial["presentation_order"] != "P1"):
                raise ExecutionError("invalid_probe_assignment")
        packet_text = packet_bytes.decode("utf-8")
        prompt = render_prompt(self.prompts, stim, packet_text, trial)
        if sha256_text(prompt) != trial["request_sha256"]:
            raise ExecutionError("request_hash_mismatch")
        return prompt, packet_text


# Raw transport errors and CLI stdout/stderr are never written to artifacts. Reject
# response fields carrying machine identifiers or credentials instead of editing quotes.
PRIVATE_TEXT = re.compile(
    r"(?<!\w)[A-Za-z]:[\\/]|\\\\[^\s\\]+\\|(?<![\w/.:])/(?:home|Users|mnt|root|tmp|var|etc|opt|srv|private|Volumes)/[\w.~%$-]+"
    r"|(?<!\w)[\w.+-]+@[\w.-]+|\b(?:sk-|gh[pousr]_|github_pat_|xox[baprs]-)[\w-]{10,}"
    r"|\bBearer\s+[\w.~+/-]{12,}=*|-----BEGIN [A-Z ]*PRIVATE KEY-----",
    re.IGNORECASE,
)
IP_CANDIDATE = re.compile(r"(?<![\w:])(?:\d{1,3}(?:\.\d{1,3}){3}|(?:[a-f0-9]{0,4}:){2,}[a-f0-9:.]*)(?![\w:])", re.I)
CREDENTIAL_NAME = re.compile(r"(?:API_KEY|TOKEN|PASSWORD|SECRET|PRIVATE_KEY)$")


class PrivacyCheck:
    def __init__(self) -> None:
        creds = [
            value for name, value in os.environ.items()
            if value and (CREDENTIAL_NAME.search(name) or name == "ARIS_OPUS")
        ]
        creds.extend(
            value for name, value in read_env_local().items()
            if value and (CREDENTIAL_NAME.search(name) or name == "ARIS_OPUS")
        )
        self.credentials = tuple(dict.fromkeys(creds))
        names = {os.environ.get(key, "") for key in ("USERNAME", "USER", "LOGNAME", "COMPUTERNAME", "HOSTNAME")}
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


def safe_project_path(path: Path, privacy: PrivacyCheck) -> str | None:
    resolved = path.resolve()
    if resolved.is_relative_to(REPO_ROOT):
        rel = resolved.relative_to(REPO_ROOT).as_posix()
        if not privacy.blocked(rel):
            return rel
    return None


def write_json(path: Path, value: dict) -> None:
    """Replace summaries/manifests atomically after writing UTF-8 JSON."""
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


class JsonlAppender:
    def __init__(self, handle) -> None:
        self.handle = handle
        self.lock = Lock()
        if handle.seek(0, os.SEEK_END):
            handle.seek(-1, os.SEEK_END)
            if handle.read(1) != b"\n":
                raise ExecutionError("incomplete_result_log")

    def append(self, record: dict) -> None:
        data = (json.dumps(record, allow_nan=False) + "\n").encode("utf-8")
        with self.lock:
            self.handle.write(data)
            self.handle.flush()
            os.fsync(self.handle.fileno())


@contextmanager
def exclusive_jsonl(path: Path):
    """One batch process per output file, including during resume."""
    with path.open("a+b") as handle:
        if os.name == "nt":
            import msvcrt

            # A byte past any result data keeps concurrent readers unblocked.
            handle.seek(1 << 40)
            try:
                msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
            except OSError:
                raise ExecutionError("result_log_already_in_use") from None
        else:
            import fcntl

            try:
                fcntl.flock(handle.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
            except OSError:
                raise ExecutionError("result_log_already_in_use") from None
        yield JsonlAppender(handle)


def positive_int(text: str) -> int:
    try:
        value = int(text)
    except ValueError:
        value = 0
    if value < 1:
        raise argparse.ArgumentTypeError("expected a positive integer")
    return value


@dataclass(frozen=True)
class Reply:
    text: str | None = None
    reasoning: str | None = None
    usage: dict | None = None
    finish_reason: str | None = None
    error: str | None = None
    retries: tuple[str, ...] = ()
    attempts: int = 1


def chat_completion(
    provider: str, model: str, prompt: str, key: str, max_tokens: int, timeout: int,
    reasoning_effort: str | None = None,
) -> Reply:
    import httpx

    base_url, _ = HTTP_ROUTES[provider]
    payload: dict[str, object] = {"model": model, "messages": [{"role": "user", "content": prompt}]}
    if provider == "openai_direct_api":
        payload["max_completion_tokens"] = max_tokens
        if reasoning_effort and reasoning_effort not in ("default", "default_reasoning"):
            payload["reasoning_effort"] = reasoning_effort
        use_trust_env = True
    else:
        payload["max_tokens"] = max_tokens
        use_trust_env = False
    retries = []
    for attempt in range(1, HTTP_MAX_ATTEMPTS + 1):
        try:
            response = httpx.post(
                f"{base_url}/chat/completions", headers={"Authorization": f"Bearer {key}"},
                json=payload, timeout=timeout, follow_redirects=False, trust_env=use_trust_env,
            )
        except httpx.TimeoutException:
            reason = "timeout"
        except httpx.TransportError:
            reason = "transport_error"
        except httpx.HTTPError:
            return Reply(error="http_request_error", retries=tuple(retries), attempts=attempt)
        else:
            status = response.status_code
            if 200 <= status < 300:
                try:
                    data = response.json()
                    choice = data["choices"][0]
                    message = choice["message"]
                    content = message.get("content")
                    reasoning = message.get("reasoning_content")
                    usage = data.get("usage")
                    finish = choice.get("finish_reason")
                    if not all(isinstance(v, str) or v is None for v in (content, reasoning, finish)):
                        raise TypeError
                    if usage is not None and not isinstance(usage, dict):
                        raise TypeError
                    json.dumps(usage, allow_nan=False)
                    if message.get("tool_calls") or message.get("function_call"):
                        return Reply(usage=usage, error="unexpected_http_tool_call", retries=tuple(retries), attempts=attempt)
                except (ValueError, TypeError, AttributeError, KeyError, IndexError):
                    return Reply(error="invalid_http_response", retries=tuple(retries), attempts=attempt)
                return Reply(content, reasoning, usage, finish, retries=tuple(retries), attempts=attempt)
            reason = f"http_{status}"
            if status != 429 and not 500 <= status < 600:
                return Reply(error=reason, retries=tuple(retries), attempts=attempt)
        if attempt == HTTP_MAX_ATTEMPTS:
            return Reply(error=reason, retries=tuple(retries), attempts=attempt)
        retries.append(reason)
        delay = 4 * (2 ** (attempt - 1)) if reason == "http_429" else 2 ** (attempt - 1)
        time.sleep(delay)
