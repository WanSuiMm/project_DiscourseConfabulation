"""Dispatch only the frozen Seam-Break cloud requests. No local scoring.

python -B collect.py first [sol luna flash pro]
python -B collect.py rest  [sol luna flash pro]

Omit the slots to select all four. The first request counts toward each 36.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import threading
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

import httpx

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "scripts"))
from run_rr_calm_v1 import ResponsePrivacyCheck
from execution_support import ExecutionError, exclusive_jsonl, load_env_key, write_json

OPENAI = "https://api.openai.com/v1/chat/completions"
BEIJING = "https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions"
DEEPSEEK = "https://api.deepseek.com/v1/chat/completions"
ROUTES = {
    "sol": (OPENAI, "OPENAI_API_KEY", "gpt-6.2-sol", "xhigh"),
    "luna": (OPENAI, "OPENAI_API_KEY", "gpt-6-luna", "xhigh"),
    "flash": (BEIJING, "DASHSCOPE_API_KEY", "deepseek-v4.1-flash-1017", "max"),
    "pro": (DEEPSEEK, "DEEPSEEK_API_KEY", "deepseek-v4-pro", "max"),
}
FIELDS = ("trial_id", "slot", "case", "arm", "request_sha256", "payload_sha256")
ATTEMPTS = 3
WORKERS = 8


def now():
    return datetime.now(timezone.utc).isoformat()


def encode(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, allow_nan=False) + "\n").encode()


def digest(value):
    return hashlib.sha256(value if isinstance(value, bytes) else value.encode()).hexdigest()


def require(ok, reason):
    if not ok:
        raise ExecutionError(reason)


def read_log(path):
    data = path.read_bytes() if path.exists() else b""
    require(not data or data.endswith(b"\n"), "partial_log")
    return [json.loads(line) for line in data.splitlines()]


def append(path, row):
    with path.open("ab") as handle:
        handle.write(encode(row))
        handle.flush()
        os.fsync(handle.fileno())


def load_plan(privacy):
    raw = (HERE / "requests.jsonl").read_bytes()
    frozen = json.loads((HERE / "FROZEN.json").read_bytes())
    require(digest(raw) == frozen["requests_sha256"], "requests_digest_mismatch")
    rows = [json.loads(line) for line in raw.splitlines()]
    require(len(rows) == len({q["trial_id"] for q in rows}) == 144, "invalid_trial_set")
    cells, prompts = set(), {}
    for q in rows:
        slot, case, arm = q["slot"], q["case"], q["arm"]
        url, _, model, effort = ROUTES[slot]
        body = q["body"]
        prompt = body["messages"][0]["content"]
        require(isinstance(prompt, str) and prompt.strip() and not privacy.blocked(q), "unsafe_request")
        expected = dict(model=model, reasoning_effort=effort, messages=[dict(role="user", content=prompt)])
        expected["max_completion_tokens" if url == OPENAI else "max_tokens"] = 16384
        if slot == "flash":
            expected.update(enable_thinking=True, stream=False)
        elif "stream" in body:
            expected["stream"] = False
        require(encode(expected) == encode(body), "unexpected_payload")
        require(digest(prompt) == q["request_sha256"] and digest(encode(body)) == q["payload_sha256"],
                "payload_digest_mismatch")
        require(prompts.setdefault((case, arm), digest(prompt)) == digest(prompt), "cross_slot_drift")
        cells.add((slot, case, arm))
    cases = {q["case"] for q in rows}
    require(len(cases) == 18 and len(set(prompts.values())) == 36 and cells == {
        (slot, case, arm) for slot in ROUTES for case in cases for arm in ("topic_calm", "uptake_calm")
    }, "invalid_design")
    return rows, digest(raw)


def matches(slot, echo):
    model = ROUTES[slot][2]
    if slot == "flash":
        return echo == model
    return isinstance(echo, str) and re.fullmatch(
        re.escape(model) + r"(?:-(?:\d{4}|20\d{2}-\d{2}-\d{2}|20\d{6}))?", echo, re.I
    ) is not None


def numeric_usage(value):
    if not isinstance(value, dict):
        return {}
    return {k: numeric_usage(v) if isinstance(v, dict) else v for k, v in value.items()
            if re.fullmatch(r"[a-z_]{1,64}", k) and (type(v) is int or isinstance(v, dict))}


def receive(response, slot, privacy, info):
    """Keep final content and numeric counts only. Never log provider error bodies."""
    status = info["http_status"] = response.status_code
    if not response.is_success:
        if status in (401, 403):
            return "authentication_or_access", False, None
        if status == 402 or re.search(
            r"quota|insufficient|balance|billing|arrear|credit|额度|欠费|余额", response.text, re.I
        ):
            return "quota_or_balance", False, None
        return "http_error", status in (408, 429, 500, 502, 503, 504, 522, 524), None
    try:
        data = response.json()
        choice = data["choices"][0]
        message = choice["message"]
        answer = message.get("content")
        usage = numeric_usage(data.get("usage"))
        info.update(returned_model=data.get("model"), finish_reason=choice.get("finish_reason"),
                    token_usage=usage, thinking_observed=bool(message.get("reasoning_content")
                    or usage.get("completion_tokens_details", {}).get("reasoning_tokens")))
    except (ValueError, AttributeError, KeyError, IndexError, TypeError):
        return "malformed_response", False, None
    for field in ("returned_model", "finish_reason"):
        value = info[field]
        if not isinstance(value, str) or not re.fullmatch(r"[\w./:-]{1,128}", value) or privacy.blocked(value):
            info[field] = None
    if not isinstance(answer, str) or not answer.strip():
        return "empty_content", False, None
    if privacy.blocked(answer) or re.search(r"<(?:think|reasoning)>", answer, re.I):
        return "unsafe_content", False, None
    if not matches(slot, info["returned_model"]):
        return "model_mismatch", False, answer
    if info["finish_reason"] != "stop" or message.get("tool_calls") or message.get("function_call"):
        return "incomplete_or_tool_call", False, answer
    if not usage.get("total_tokens"):
        return "missing_usage", False, answer
    if slot == "flash" and not info["thinking_observed"]:
        return "thinking_unverified", False, answer
    return None, False, answer


class Batch:
    def __init__(self, slot, rows, privacy):
        self.slot = slot
        self.url, self.env, self.model, self.effort = ROUTES[slot]
        self.out = HERE / "cloud" / slot
        self.plan = {q["trial_id"]: q for q in rows if q["slot"] == slot}
        self.privacy = privacy
        self.lock = threading.Lock()
        self.stop = threading.Event()
        self.error = None
        self.done = set()
        self.held = 0
        self.attempts = 0
        self.usage = dict(prompt_tokens=0, completion_tokens=0, total_tokens=0)

    def count(self, info):
        self.attempts += 1
        for key in self.usage:
            self.usage[key] += info.get("token_usage", {}).get(key, 0)

    def status(self, state):
        report = dict(slot=self.slot, model_id=self.model, updated_at=now(), planned=len(self.plan),
                      completed=len(self.done), remaining=len(self.plan) - len(self.done), held=self.held,
                      attempts=self.attempts, usage=self.usage, state=state, error=self.error)
        write_json(self.out / "STATUS.json", report)

    def halt(self, error):
        self.error = self.error or error
        self.stop.set()

    def resume(self, mode):
        for row in read_log(self.out / "trials_results.jsonl"):
            tid = row["trial_id"]
            require(tid in self.plan and tid not in self.done and
                    all(row[k] == self.plan[tid][k] for k in FIELDS) and row["model_id"] == self.model
                    and matches(self.slot, row["returned_model"]) and row["finish_reason"] == "stop"
                    and row["raw_response"].strip() and digest(row["raw_response"]) == row["answer_sha256"],
                    "resume_mismatch")
            self.done.add(tid)
        attempts = read_log(self.out / "attempts.jsonl")
        for info in attempts:
            self.count(info)
        self.held = len(read_log(self.out / "held.jsonl"))
        require(not self.held, "held_response_review")
        require(not any(a.get("error") == "unsafe_content" for a in attempts), "unsafe_content_review")
        closed = {a["dispatch_id"] for a in attempts}
        require(all(d["dispatch_id"] in closed or d["trial_id"] in self.done
                    for d in read_log(self.out / "dispatches.jsonl")), "unresolved_dispatch")
        pending = [q for tid, q in self.plan.items() if tid not in self.done]
        if mode == "first":
            return [] if self.done else pending[:1]
        require(next(iter(self.plan)) in self.done, "first_required")
        return pending

    def send(self, q):
        try:
            for attempt in range(1, ATTEMPTS + 1):
                with self.lock:
                    if self.stop.is_set():
                        return
                    info = {k: q[k] for k in FIELDS}
                    info.update(model_id=self.model, reasoning_config=self.effort, started_at=now(),
                                attempt=attempt, dispatch_id=os.urandom(16).hex())
                    append(self.out / "dispatches.jsonl", info)
                try:
                    response = self.client.post(self.url, content=encode(q["body"]))
                    error, retry, answer = receive(response, self.slot, self.privacy, info)
                except httpx.TransportError:
                    error, retry, answer = "transport_error", True, None
                info.update(completed_at=now(), error=error)
                with self.lock:
                    if error and (not retry or attempt == ATTEMPTS):
                        self.halt(error)
                    if answer is not None:
                        row = dict(info, raw_response=answer, answer_sha256=digest(answer))
                        if error:
                            append(self.out / "held.jsonl", row)
                            self.held += 1
                        else:
                            append(self.out / "trials_results.jsonl", row)
                            self.done.add(q["trial_id"])
                    append(self.out / "attempts.jsonl", info)
                    self.count(info)
                    self.status("stopping" if self.error else "running")
                if not retry or self.stop.wait(4 * 2 ** (attempt - 1)):
                    return
        except Exception:
            with self.lock:
                self.halt("client_or_io_failure")

    def run(self, mode, plan_hash, command):
        private = HERE / "private"
        private.mkdir(exist_ok=True)
        self.out.mkdir(parents=True, exist_ok=True)
        # The OS lock spans resume, dispatch and final status. A competing process
        # never writes the live collector's status or sends a duplicate request.
        with exclusive_jsonl(private / f"{self.slot}.launches.jsonl") as launches:
            try:
                pending = self.resume(mode)
                if pending:
                    key = load_env_key(self.env)
                    require(bool(key), "missing_service_configuration")
                    workers = min(WORKERS, len(pending))
                    launches.append(dict(started_at=now(), pid=os.getpid(), command=command,
                                         slot=self.slot, host=self.url, gpu="managed provider",
                                         model_id=self.model, output=f"cloud/{self.slot}/",
                                         pending=len(pending), workers=workers, requests_sha256=plan_hash,
                                         code_sha256=digest(Path(__file__).read_bytes())))
                    self.status("running")
                    headers = {"Authorization": "Bearer " + key, "Content-Type": "application/json"}
                    with httpx.Client(headers=headers, timeout=httpx.Timeout(420, connect=22),
                                      trust_env=self.url == OPENAI, follow_redirects=False) as self.client:
                        with ThreadPoolExecutor(max_workers=workers) as pool:
                            list(pool.map(self.send, pending))
            except ExecutionError as exc:
                self.halt(str(exc))
            except Exception:
                self.halt("client_or_io_failure")
            state = "complete" if len(self.done) == len(self.plan) else "first_complete"
            self.status("stopped" if self.error else state)
            return self.error or state


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("first", "rest"))
    parser.add_argument("slots", nargs="*", metavar="SLOT")
    args = parser.parse_args()
    slots = args.slots or list(ROUTES)
    if len(set(slots)) != len(slots) or set(slots) - ROUTES.keys():
        parser.error("select each of sol, luna, flash, pro at most once")
    try:
        privacy = ResponsePrivacyCheck()
        rows, plan_hash = load_plan(privacy)
    except ExecutionError as exc:
        print(str(exc), flush=True)
        return 2
    except Exception:
        print("invalid_frozen_inputs", flush=True)
        return 2
    command = "python -B collect.py " + " ".join(sys.argv[1:])

    def collect(slot):
        try:
            state = Batch(slot, rows, privacy).run(args.mode, plan_hash, command)
        except ExecutionError as exc:
            state = str(exc)
        except Exception:
            state = "output_unavailable"
        print(slot, state, flush=True)
        return state in {"first_complete", "complete"}

    with ThreadPoolExecutor(max_workers=len(slots)) as pool:
        return 0 if all(list(pool.map(collect, slots))) else 2


if __name__ == "__main__":
    sys.exit(main())
