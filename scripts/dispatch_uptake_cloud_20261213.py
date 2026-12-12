"""One-shot v2.0 expansion. No evaluation, no replays, one process per lane."""
import argparse
import hashlib
import json
import os
import re
import sys
import tempfile
from collections import Counter
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
from pathlib import Path

import run_uptake_v2_opencode as go
import run_uptake_v2_deepseek as ds
import run_uptake_v2_interventions as interventions
from execution_support import exclusive_jsonl, write_json, load_env_key

ROOT = go.REPO_ROOT
RUNS = ROOT / "runs"
OUT = RUNS / "uptake_v2_cloud_20261213"
sys.path.insert(0, str(ROOT / "benchmark/gr-reversibility-ablation-v1.0/scripts"))
import run_gr_rev as rev

LANES = {
    "qwen": ("opencode-go/qwen4-max", "qwen4_max", "xhigh", 2),
    "kimi": ("opencode-go/kimi-k3.1-pro", "kimi_k3_1_pro", "max", 2),
    "flash": ("deepseek-flash", "deepseek_v4_1_flash", "max", 8),
    "pro": ("deepseek-v4-pro", "deepseek_v4_pro", "max", 4),
}
ARMS = ("v2_order_warn_q0", "v1_q1_audit", "v1_q0_conflict_hint", "v1_q1_evolve_only")
now = go.utc_now_iso
go.MAX_CLI_ATTEMPTS = ds.HTTP_MAX_ATTEMPTS = 1
TIMEOUT = 420
CAP = 16384


def check(ok, reason):
    if not ok:
        raise RuntimeError(reason)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_rows(path):
    return go.load_jsonl(path) if path.exists() else []


def immutable(path, data):
    if path.exists():
        check(path.read_bytes() == data, "frozen_plan_conflict")
    else:
        with path.open("xb") as fp:
            fp.write(data)
            fp.flush()
            os.fsync(fp.fileno())


def json_bytes(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, allow_nan=False) + "\n").encode()


def build(lane):
    model, slot, effort, _ = LANES[lane]
    spec = dict(model_id=model, slot_id=slot, reasoning_config=effort, provider="deepseek_direct_api")
    if model.startswith("opencode-go/"):
        for split in ("main_p1", "p0_control"):
            yield split, go.build_trials(split, model, slot, effort), f"pragmatic_uptake_v2_0_{split}_v1_sol_20261211"
        return
    for order, split in (("p1", "main_p1"), ("p0", "p0_control")):
        trials = rev.build_trials(split, "v1_delimited", spec)
        for t in trials:
            t["prompt_id"] = "Q0"
        yield "gr_rev_" + order, trials, f"gr_reversibility_v1_0_{order}_v1_sol_20261211"
    for arm in ARMS:
        yield arm, interventions.build_trials(arm, spec), f"pragmatic_uptake_v2_0_p1_{arm}_sol_20261212"
    trials = ds.build_trials("main_p1", model, slot, "low")
    for t in trials:
        t["trial_id"] += "__low"
    baseline = "deepseek_flash" if lane == "flash" else "deepseek_v4_pro"
    yield "effort_low", trials, f"pragmatic_uptake_v2_0_main_p1_v1_{baseline}_20261212"


def freeze(lane, privacy):
    directory = OUT / lane
    directory.mkdir(exist_ok=True, parents=True)
    seen, groups = set(), []
    model, slot, _, workers = LANES[lane]
    for arm, trials, prior in build(lane):
        source = RUNS / prior / "trials_results.jsonl"
        ref = {x["stimulus_id"]: (x["input_sha256"], x["request_sha256"])
               for x in read_rows(source) if x["execution_status"] == "completed"}
        expected = 54 if arm.startswith("gr_rev") else 270
        check(len(trials) == len(ref) == expected, "reference_size")
        check(len({t["stimulus_id"] for t in trials}) == expected, "duplicate_input")
        for t in trials:
            check(t["trial_id"] not in seen, "duplicate_trial")
            seen.add(t["trial_id"])
            check((t["input_sha256"], t["request_sha256"]) == ref[t["stimulus_id"]], "reference_mismatch")
            check(t["request_sha256"] == go.sha256_text(t["prompt"]), "prompt_mismatch")
            check(not privacy.blocked(t["prompt"]), "privacy_check")
            t["arm"] = arm
        dst = directory / arm
        dst.mkdir(exist_ok=True)
        immutable(dst / "requests.jsonl", b"".join(json_bytes(t) for t in trials))
        first = trials[0]
        settings = (dict(flags=["--pure", "--format", "json", "--thinking", "--variant", first["reasoning_config"]],
                         permissions="deny", cli_tools_allowed=False) if lane in ("qwen", "kimi")
                    else dict(endpoint=ds.DEEPSEEK_BASE_URL + "/chat/completions", max_tokens=CAP,
                              reasoning_effort=first["reasoning_config"], messages="one user message", tools=[]))
        meta = dict(run_id=OUT.name+"_"+lane+"_"+arm, arm=arm, slot_id=slot, model_id=model,
                    provider=first["provider"], reasoning_config=first["reasoning_config"], settings=settings,
                    seed=None, timeout_s=TIMEOUT, workers=workers, max_client_attempts=1,
                    split=first["split"], view=first["view"], prompt_id=first["prompt_id"],
                    benchmark="gr-reversibility-ablation-v1.0" if arm.startswith("gr_rev") else "pragmatic-uptake-v2.0",
                    total_planned=expected, reference=prior, reference_sha256=digest(source),
                    requests_sha256=digest(dst/"requests.jsonl"))
        immutable(dst / "MANIFEST.json", json_bytes(meta))
        groups.append((dst, meta, trials))
    check(len(seen) == (540 if lane in ("qwen", "kimi") else 1458), "lane_size")
    return groups


def invoke(t, key, privacy, exe, rid):
    try:
        rec = (go.run_one(exe, t, key, TIMEOUT, rid, privacy) if exe
               else ds.run_one(t, key, CAP, TIMEOUT, rid, privacy))
    except Exception as exc:
        rec = dict(run_id=rid, raw_response=None, token_usage=None, attempts=1, retries=[],
                   finish_reason=None, retry_reason="exception_" + type(exc).__name__,
                   completed_at=now(), execution_status="technical_error", substantive=False)
    rec.update({k: v for k, v in t.items() if k != "prompt"})
    text = rec.get("raw_response") or ""
    if rec["execution_status"] == "completed" and re.search(r"<(?:tool_call|function_call)\b", text, re.I):
        rec.update(execution_status="tool_markup", substantive=False, retry_reason="inspect_markup")
    rec["answer_sha256"] = go.sha256_text(text) if text else None
    rec["full_text"] = bool(rec["substantive"] and rec.get("finish_reason") in ("stop", "end_turn"))
    return rec


def launch(lane, prepare):
    directory = OUT / lane
    privacy = go.ResponsePrivacyCheck()
    groups = freeze(lane, privacy)
    size = sum(len(g[2]) for g in groups)
    if prepare:
        print(lane, "frozen", size, flush=True)
        return
    is_go = lane in ("qwen", "kimi")
    key = load_env_key("OPENCODE_GO_API_KEY" if is_go else "DEEPSEEK_API_KEY")
    check(bool(key), "missing_credential")
    exe = go.resolve_opencode() if is_go else None
    if is_go:
        tmp = directory / "tmp"
        tmp.mkdir(exist_ok=True)
        tempfile.tempdir = str(tmp)
        os.environ.update(TEMP=str(tmp), TMP=str(tmp), TMPDIR=str(tmp))
    workers = LANES[lane][-1]
    manifest = dict(lane=lane, started_at=now(), pid=os.getpid(), total_planned=size,
                    source_hashes={Path(f).name:digest(Path(f)) for f in
                                   (__file__, go.__file__, ds.__file__, interventions.__file__, rev.__file__)},
                    method="local dispatch, remote inference", gpu=None, command=sys.argv[1:])
    with exclusive_jsonl(directory/"dispatches.jsonl") as journal:
        immutable(directory/f"launch_{os.getpid()}.json", json_bytes(manifest))
        prev = read_rows(directory/"dispatches.jsonl")
        started = {a["trial_id"] for a in prev}
        check(len(prev) == len(started), "duplicate_dispatch")
        allrows = [x for dst, _, _ in groups for x in read_rows(dst/"trials_results.jsonl")]
        ids = {t["trial_id"] for _, _, ts in groups for t in ts}
        check(started <= ids and len(allrows) == len({a["trial_id"] for a in allrows}) and
              {a["trial_id"] for a in allrows} <= started, "unmatched_record")
        counts = Counter(x["execution_status"] for x in allrows)
        full = sum(x["full_text"] for x in allrows)
        def status(state, arm, why=None):
            write_json(directory/"STATUS.json", dict(lane=lane, pid=os.getpid(), updated_at=now(), state=state,
                       arm=arm, total_planned=size, dispatched=len(started), returned=sum(counts.values()),
                       full_text=full, counts=dict(counts), left_to_send=size-len(started), pause_reason=why))
        status("starting", None)
        for dst, meta, trials in groups:
            pending = iter(t for t in trials if t["trial_id"] not in started)
            active, failures, pause = {}, 0, None
            arm = meta["arm"]
            limit = 1
            with exclusive_jsonl(dst/"trials_results.jsonl") as writer, ThreadPoolExecutor(workers) as pool:
                while True:
                    while not pause and len(active) < limit:
                        t = next(pending, None)
                        if t is None:
                            break
                        journal.append(dict(trial_id=t["trial_id"], request_sha256=t["request_sha256"],
                                            arm=arm, dispatched_at=now(), pid=os.getpid()))
                        started.add(t["trial_id"])
                        active[pool.submit(invoke, t, key, privacy, exe, meta["run_id"])] = t
                    status("draining" if pause else "running", arm, pause)
                    if not active:
                        break
                    for job in wait(active, return_when=FIRST_COMPLETED)[0]:
                        active.pop(job)
                        rec = job.result()
                        writer.append(rec)
                        counts[rec["execution_status"]] += 1
                        full += int(rec["full_text"])
                        err = rec.get("retry_reason")
                        if rec["full_text"]:
                            failures, limit = 0, workers
                        elif err == "content_filter_blocked":
                            failures += 1
                        else:
                            failures += 1
                            if err in ("http_400", "http_401", "http_402", "http_403", "http_404",
                                       "http_429", "opencode_quota_or_rate_limit", "tool_call_detected",
                                       "privacy_blocked_record", "privacy_blocked_response") or limit == 1:
                                pause = err or "check_first_response"
                        if failures >= 3:
                            pause = err or "three_incomplete"
                        if sum(counts.values()) <= 2 or sum(counts.values()) % 10 == 0 or pause:
                            print(lane, arm, sum(counts.values()), full, err, flush=True)
            if pause:
                status("paused", arm, pause)
                return
        status("complete" if full == size else "closed_with_gaps", None)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("lane", choices=LANES)
    parser.add_argument("--submit", action="store_true")
    args = parser.parse_args()
    check(OUT.drive.lower() == "d:" and OUT.resolve().is_relative_to(RUNS.resolve()), "output_location")
    launch(args.lane, not args.submit)
