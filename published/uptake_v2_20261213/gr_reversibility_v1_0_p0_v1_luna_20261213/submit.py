"""Submit the missing Luna P0 control via the existing cloud client, first item included."""
import json
import os
import sys
from pathlib import Path

out = Path(__file__).resolve().parent
sys.path.insert(0, str(out.parents[1] / "benchmark/gr-reversibility-ablation-v1.0/scripts"))
import run_gr_rev as gr
import execution_support as es

def submit():
    spec = gr.resolve_model("gpt_6_luna")
    assert (spec["provider"], spec["model_id"], spec["reasoning_config"]) == ("openai_direct_api", "gpt-6-luna", "xhigh")
    assert es.HTTP_ROUTES[spec["provider"]] == ("https://api.openai.com/v1", "OPENAI_API_KEY")
    trials = gr.build_trials("p0_control", "v1_delimited", spec)
    ref = gr.load_jsonl(out.parent / "gr_reversibility_v1_0_p0_v1_sol_20261211/trials_results.jsonl")
    assert len(trials) == len(set(t["trial_id"] for t in trials)) == 54
    assert {t["stimulus_id"]:t["request_sha256"] for t in trials} == {t["stimulus_id"]:t["request_sha256"] for t in ref}
    req = out / "requests.jsonl"
    payload = "".join(json.dumps(x, ensure_ascii=False) + "\n" for x in trials).encode()
    if not req.exists():
        with req.open("xb") as f:
            f.write(payload)
    assert req.read_bytes() == payload
    results = out / "trials_results.jsonl"
    if results.exists() and results.stat().st_size:
        raise SystemExit("Existing records found. Inspect before resuming.")
    key = gr.load_env_key("OPENAI_API_KEY")
    if not key:
        raise SystemExit("Missing API credential")
    guard = gr.ResponsePrivacyCheck()
    first = trials[0]
    with (out / "launch.jsonl").open("a", encoding="utf-8") as log:
        log.write(json.dumps(dict(run=out.name, pid=os.getpid(), started=gr.utc_now_iso(), trial=first["trial_id"],
                                  host="api.openai.com", gpu=None, command="python -B submit.py", seed=None)) + "\n")
    es.HTTP_MAX_ATTEMPTS = 1
    row = gr.run_one(first, key, 8192, 240, out.name, guard)
    print("First formal response:", row["execution_status"], row["finish_reason"], row["retry_reason"], flush=True)
    if row["execution_status"] != "completed":
        with (out / "failed_start.jsonl").open("a", encoding="utf-8") as log:
            log.write(json.dumps(row, ensure_ascii=False) + "\n")
        return 1
    with results.open("x", encoding="utf-8") as f:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")
    if row["finish_reason"] != "stop":
        return 1
    sys.argv = ["run_gr_rev.py", "--model-slot", "gpt_6_luna", "--split", "p0_control",
                "--run-id", out.name, "--out-dir", str(out), "--workers", "10", "--resume"]
    return gr.main()

if __name__ == "__main__":
    raise SystemExit(submit())
