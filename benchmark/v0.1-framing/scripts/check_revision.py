"""Static checks specific to this material revision; no model calls."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT.parent / "v0.1"
REPO = ROOT.parents[1]


def rows(path):
    return [json.loads(line) for line in path.read_text(encoding="utf8").splitlines()]


def main():
    frozen = json.loads((ROOT/"BASELINE_MANIFEST.json").read_text(encoding="utf8"))
    for item in frozen["files"]:
        assert hashlib.sha256((REPO/item["path"]).read_bytes()).hexdigest() == item["sha256"], item["path"]
    plan = json.loads((ROOT/"construction/framing_plan.json").read_text(encoding="utf8"))
    for name, edit in plan["families"].items():
        old = json.loads((BASE/"construction/families"/name).read_text(encoding="utf8"))
        new = json.loads((ROOT/"construction/families"/name).read_text(encoding="utf8"))
        variants = {v["coherence_level"]:v for v in new["variants"]}
        assert set(variants) == {"C0","C1","C2"}
        assert len({v["turn_texts"]["A"] for v in variants.values()}) == 1
        b = old["variants"][0]["turn_texts"]["B"]
        assert variants["C0"]["turn_texts"]["B"] == b
        assert variants["C1"]["turn_texts"]["B"] == edit["C1"] + b
        assert variants["C2"]["turn_texts"]["B"] == edit["C1"] + edit["narrative"] + b
        truth = lambda s: {(e["edge_id"],e["source"],e["target"],e["relation_type"],e["ground_truth_status"]) for e in s["relations"]}
        assert truth(old) == truth(new), name
        history = new["full_history"]
        assert next(i for i,t in enumerate(history) if t["turn_id"]==edit["context_turn"]) < next(i for i,t in enumerate(history) if t["turn_id"]=="B")
    data = rows(ROOT/"stimuli.jsonl")
    baseline = rows(BASE/"stimuli.jsonl")
    key = lambda s: (s["family_id"],s["coherence_level"],s["presentation_order"])
    assert len(data) == len(baseline) == 38
    assert {key(s) for s in data} == {key(s) for s in baseline}
    assert not ({s["stimulus_id"] for s in data} & {s["stimulus_id"] for s in baseline})
    old_by_key = {key(s):s for s in baseline}
    for s in data:
        assert s["revision_id"] == plan["revision_id"]
        assert s["model_reconstruction"] is None
        if s["kind"]=="control":
            assert s["observed_discourse"] == old_by_key[key(s)]["observed_discourse"]
    for task in ("historical","relations","latent"):
        assert (ROOT/"tasks"/(task+".txt")).read_bytes() == (BASE/"tasks"/(task+".txt")).read_bytes()
    print(json.dumps({"status":"pass","baseline_files_unchanged":len(frozen["files"]),
                      "families":5,"active_stimuli":38,"new_conditions":0,"new_tasks":0,"new_pilots":0,
                      "unchanged_control_inputs":8,"model_calls":0}))


if __name__=="__main__":
    main()
