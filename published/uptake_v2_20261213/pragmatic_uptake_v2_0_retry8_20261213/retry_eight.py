"""One independent OpenCode Go attempt per exceptional slot, with an append-only receipt."""
from __future__ import annotations

import csv
import json
import os
import re
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import run_uptake_v2_opencode as runner

INDEX = ROOT / "runs/pragmatic_uptake_v2_0_nine_models_20261213/TRIAL_INDEX.tsv"
EXPECTED = {("MiMo-Flash", "pu05", "P1", "C2", "tool_markup_only"),
            ("Haiku55", "pu30", "P1", "C0", "truncated")}
EXPECTED.update(("Haiku55", "pu83", o, c, "blocked") for o in ("P0", "P1") for c in ("C0", "C1", "C2"))
MODELS = {"Haiku55": ("opencode-go/claude-haiku-5-5", "max"),
          "MiMo-Flash": ("opencode-go/mimo-v2.6-flash", "default_thinking")}


def plan():
    with INDEX.open(encoding="utf-8", newline="") as fh:
        records = [d for d in csv.DictReader(fh, delimiter="\t") if d["text_status"] != "text"]
    keys = {(d["model"], d["family"][:4], d["order"], d["condition"], d["text_status"]) for d in records}
    if keys != EXPECTED or len(records) != 8:
        raise RuntimeError("Exception list changed")
    requests = []
    for d in records:
        source = ROOT / d["source_jsonl"]
        orig = runner.load_jsonl(source)[int(d["line"]) - 1]
        raw = (ROOT / d["packet"]).read_bytes()
        prompt = raw.decode("utf-8") + "\n\n" + runner.FIXED_PROMPT_Q0
        if (orig["stimulus_id"] != d["stimulus_id"] or
                orig["input_sha256"] != runner.hashlib.sha256(raw).hexdigest() or
                orig["request_sha256"] != d["request_sha256"] or
                runner.sha256_text(prompt) != d["request_sha256"] or
                (orig["model_id"], orig["reasoning_config"]) != MODELS[d["model"]] or
                orig["provider"] != "opencode_go_cli" or orig["prompt_id"] != "Q0"):
            raise RuntimeError("Frozen request or model mismatch")
        trial = {k: orig[k] for k in (
            "trial_id", "family_id", "stimulus_id", "relation_category", "is_genuine_reinstatement",
            "is_underdetermined", "slot_id", "model_id", "provider", "reasoning_config", "split",
            "view", "prompt_id", "presentation_order", "uptake_condition", "request_sha256", "input_sha256")}
        trial.update(prompt=prompt, original_slot=d)
        requests.append(trial)
    return sorted(requests, key=lambda x: x["original_slot"]["text_status"] == "blocked")


def main():
    req = plan()
    if sys.argv[1:] != ["--submit-eight"]:
        raise SystemExit("No dispatch. Requires --submit-eight")
    if HERE.drive.lower() != "d:" or HERE.parent != ROOT / "runs":
        raise RuntimeError("Expected D drive run destination")
    exe = runner.resolve_opencode()
    key = runner.load_env_key("OPENCODE_GO_API_KEY")
    if not key:
        raise RuntimeError("No OpenCode Go credential")
    private = runner.ResponsePrivacyCheck()
    if private.blocked(req):
        raise RuntimeError("Prompt privacy check failed")
    runner.MAX_CLI_ATTEMPTS = 1
    temp = HERE / "temp"
    temp.mkdir(exist_ok=True)
    os.environ.update(TEMP=str(temp), TMP=str(temp), TMPDIR=str(temp))
    runner.tempfile.tempdir = str(temp)
    started = runner.utc_now_iso()
    manifest = dict(run_id=HERE.name, started_at=started, benchmark="pragmatic-uptake-v2.0", count=8,
                    provider="opencode_go_cli", flags=["--pure", "--format json", "--thinking"],
                    variant="Haiku max, MiMo default_thinking", source_commit="bd94a8f", trials_per_slot=1,
                    max_workers=3, timeout_s=400, input="requests.jsonl", output="trials_results.jsonl",
                    objective="Recover missing or truncated text. Preserve all initial records.",
                    control="Same model, effort, view, packet, Q0 and CLI channel. No extra prompt or tools.",
                    success="Normal stop with answer text, subject to direct reading. Never merge automatically.",
                    seed="provider default, not exposed")
    with (HERE/"MANIFEST.json").open("x", encoding="utf-8") as fp:
        json.dump(manifest, fp, indent=2)
    with (HERE/"requests.jsonl").open("x", encoding="utf-8") as fp:
        for d in req:
            fp.write(json.dumps(d, ensure_ascii=False)+"\n")
    print("Launch", HERE.name, "PID", os.getpid(), started, flush=True)
    status = {"started":started, "planned":8, "outcomes":{}}
    runner.write_json(HERE/"STATUS.json",status)
    with (HERE/"trials_results.jsonl").open("x", encoding="utf-8") as fp, ThreadPoolExecutor(max_workers=3) as pool:
        futures = {pool.submit(runner.run_one, exe, t, key, 400, HERE.name, private): t for t in req}
        for f in as_completed(futures):
            t = futures[f]
            try:
                row = f.result()
            except Exception as exc:
                row = dict(trial_id=t["trial_id"], raw_response=None, retry_reason=type(exc).__name__,
                           execution_status="technical_error")
            row["original_slot"] = t["original_slot"]
            body = (row.get("raw_response") or "").strip()
            outcome = row.get("retry_reason") or row.get("finish_reason") or "unspecified"
            if re.fullmatch(r"<tool_call>.*?</tool_call>", body, re.I | re.S):
                outcome = "tool_markup_only"
            elif not body and outcome == "stop":
                outcome = "empty_response"
            row["retry_outcome"] = outcome
            fp.write(json.dumps(row, ensure_ascii=False)+"\n")
            fp.flush()
            os.fsync(fp.fileno())
            status["outcomes"][t["trial_id"]] = outcome
            status["updated"] = runner.utc_now_iso()
            runner.write_json(HERE/"STATUS.json",status)
            print(t["trial_id"], outcome, len(body), flush=True)


if __name__ == "__main__":
    main()
