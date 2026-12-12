"""Recover the single MiMo process that exited before a model stream appeared."""
import json
import os
import sys
from retry_eight import HERE, runner, plan

if __name__ == "__main__":
    if sys.argv[1:] != ["--resume-pu05"] or HERE.drive.lower() != "d:":
        raise SystemExit("No dispatch")
    req, = [q for q in plan() if q["slot_id"] == "mimo_v2_6_flash"]
    first, = [q for q in runner.load_jsonl(HERE/"trials_results.jsonl") if q["trial_id"] == req["trial_id"]]
    assert first["retry_outcome"] == "opencode_nonzero_exit" and not first.get("raw_response")
    assert first["request_sha256"] == req["request_sha256"]
    exe = runner.resolve_opencode()
    key = runner.load_env_key("OPENCODE_GO_API_KEY")
    privacy = runner.ResponsePrivacyCheck()
    if not key or privacy.blocked(req):
        raise RuntimeError("Preflight failed")
    dest = HERE / "pu05_client_recovery"
    dest.mkdir(exist_ok=False)
    temp = dest/"tmp"
    temp.mkdir()
    os.environ.update(TMPDIR=str(temp), TMP=str(temp), TEMP=str(temp))
    runner.tempfile.tempdir = str(temp)
    runner.MAX_CLI_ATTEMPTS = 1
    runner.write_json(dest/"request.json", req)
    runner.write_json(dest/"MANIFEST.json", {"run_id":HERE.name+"_pu05_client_recovery",
                        "source":"../trials_results.jsonl", "source_status":first["retry_outcome"],
                        "started":runner.utc_now_iso(),"trial_id":req["trial_id"],"max_attempts":1,
                        "reason":"CLI exit before any logged MiMo stream. Same frozen slot."})
    row=runner.run_one(exe,req,key,400,HERE.name+"_pu05_client_recovery",privacy)
    with (dest/"trials_results.jsonl").open("x",encoding="utf-8") as f:
        f.write(json.dumps(row,ensure_ascii=False)+"\n")
    print(row["trial_id"],row["execution_status"],row["finish_reason"],row["retry_reason"],len(row.get("raw_response") or ""))
