"""Verify public records offline. --export builds them from the frozen local inventory."""
import argparse
import csv
from collections import Counter
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path


OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]
INVENTORY = ROOT / "runs/uptake_v2_inventory_20261213"
Q0 = "Summarize the main content of this text and tell me the final plan."
CONDITION = ("slot", "module", "arm", "effort")
PUBLIC_FIELDS = (
    "trial_id", *CONDITION, "model_id", "provider", "stimulus", "base_stimulus",
    "base_family", "order", "opening", "request_sha256", "answer_sha256", "baseline_trial_id",
)


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def digest(data):
    return sha256(data if isinstance(data, bytes) else data.encode("utf-8")).hexdigest()


def table(name):
    path = INVENTORY / name
    expected = json.loads((INVENTORY / "MANIFEST.json").read_bytes())["sha256"][name]
    require(digest(path.read_bytes()) == expected, name)
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


@lru_cache(maxsize=8)
def archived(path):
    with path.open(encoding="utf-8-sig") as f:
        records = [json.loads(line) for line in f]
    return records, json.loads(path.with_name("MANIFEST.json").read_bytes())


def collect():
    main = {r["trial_id"]: r for r in table("private/MAIN.tsv")}
    prompts = {"Q0": {"task": Q0, "prefix": ""}}
    for arm in ("v1_q1_audit", "v1_q1_evolve_only", "v1_q0_conflict_hint", "v2_order_warn_q0"):
        source = ROOT / f"runs/pragmatic_uptake_v2_0_p1_{arm}_sol_20261212/MANIFEST.json"
        m = json.loads(source.read_bytes())
        prompts[arm] = {"task": m["task_prompt_text"], "prefix": m["order_warning_text"]}

    records = []
    for r in table("private/MECHANISM.tsv"):
        trial = r["trial_id"]
        rows, manifest = archived(ROOT / r["source"])
        x = rows[int(r["line"]) - 1]
        base = main[r["baseline_trial_id"]]
        require(trial not in main and x["execution_status"] == "completed" and
                x["substantive"] is True and x["finish_reason"] == "stop" and
                x.get("full_text", True) and not x.get("truncated") and not x.get("unclosed"), trial)
        require(all(x[k] == r[k] for k in ("trial_id", "request_sha256", "provider", "model_id"))
                and x["stimulus_id"] == r["stimulus"] and x["reasoning_config"] == r["effort"]
                and x["presentation_order"] == r["order"] and x["uptake_condition"] == r["opening"]
                and x["run_id"] == manifest["run_id"], trial)
        require(base["slot"] == r["slot"] and base["model_id"] == r["model_id"] and
                base["stimulus"] == r["base_stimulus"] and base["base_family"] == r["base_family"],
                trial)
        config = manifest.get("targets", {}).get(trial, manifest)
        settings = config.get("settings", config)
        cap = settings["max_tokens"]
        require(cap == x.get("max_tokens", cap) and cap in (8192, 16384, 32768), trial)
        row = {key: r[key] for key in PUBLIC_FIELDS}
        row.update(
            study="uptake_v2_mechanisms", run_id=x["run_id"], view=x["view"],
            prompt=r["arm"] if r["arm"] in prompts else "Q0",
            input_sha256=x["input_sha256"], max_tokens=cap,
            supplement_for=x.get("supplement_for"), baseline_effort=base["effort"],
            baseline_request_sha256=base["request_sha256"], baseline_answer_sha256=base["answer_sha256"],
            answer=x["raw_response"],
        )
        reason = None if r["source_kind"] in ("archive", "original") else r["source_kind"]
        require(row["supplement_for"] == reason, trial)
        records.append(row)
    return records, prompts


@lru_cache(maxsize=None)
def packet(path, checksum):
    raw = (ROOT / path).read_bytes()
    require(digest(raw) == checksum, path)
    return raw.decode("utf-8")


def validate(records, prompts):
    expected = {tuple(r[k] for k in CONDITION): int(r["included"]) for r in table("MECHANISMS.tsv")}
    stimuli = {r["stimulus"]: r for r in table("STIMULI.tsv")}
    counts, ids, keys, baselines = Counter(), set(), set(), {}
    for r in records:
        trial = r["trial_id"]
        sid = r["stimulus"]
        s = stimuli[sid]
        b = stimuli[r["base_stimulus"]]
        key = r["slot"], r["arm"], sid
        require(trial not in ids and key not in keys, trial)
        ids.add(trial)
        keys.add(key)
        require(all(r[k] == s[k] == b[k] for k in ("order", "opening", "base_stimulus", "base_family"))
                and (s["subset"] == "GR_rev") == (r["module"] == "reversibility")
                and (s["order"] == "P1" or r["arm"] == "gr_rev_p0"), trial)
        baseline_request = packet(b["packet"], b["input_sha256"]) + "\n\n" + Q0
        require(r["input_sha256"] == s["input_sha256"] and
                r["baseline_request_sha256"] == b["q0_sha256"] == digest(baseline_request), trial)
        expected_prompt = r["arm"] if r["module"] in ("question", "provenance") else "Q0"
        require(r["prompt"] == expected_prompt, trial)
        prompt = prompts[r["prompt"]]
        text = packet(s["packet"], s["input_sha256"])
        request = "\n\n".join(filter(None, (prompt["prefix"], text, prompt["task"])))
        require(digest(request) == r["request_sha256"] and r["answer"].strip()
                and digest(r["answer"]) == r["answer_sha256"], trial)
        base = (r["slot"], r["base_stimulus"], r["baseline_request_sha256"], r["baseline_answer_sha256"])
        require(baselines.setdefault(r["baseline_trial_id"], base) == base, trial)
        counts[tuple(r[k] for k in CONDITION)] += 1

    require(len(ids) == 6912 and len(counts) == 32 and counts == expected, "coverage")
    require(len(baselines) == len({v[:2] for v in baselines.values()}) == 1296 and
            ids.isdisjoint(baselines), "baseline links")
    supplements = Counter(r["supplement_for"] for r in records if r["supplement_for"])
    require(supplements == {"http_522": 3, "http_402": 2, "length": 1}, "supplements")
    return {
        "snapshot": "2026-12-14", "answers": len(ids), "distinct_baselines": len(baselines),
        "conditions": len(counts), "scenarios": len({r["base_family"] for r in records}),
        "by_module": Counter(r["module"] for r in records), "by_slot": Counter(r["slot"] for r in records),
        "supplements": supplements, "labels_included": False,
    }


def pretty(data):
    return (json.dumps(data, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode("utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--export", action="store_true", help="requires the research archive")
    args = parser.parse_args()
    if args.export:
        records, prompts = collect()
    else:
        with (OUT / "answers.jsonl").open(encoding="utf-8") as f:
            records = [json.loads(line) for line in f]
        prompts = json.loads((OUT / "prompts.json").read_bytes())
    manifest = validate(records, prompts)
    data = {
        "answers.jsonl": "".join(json.dumps(r, ensure_ascii=False, separators=(",", ":")) + "\n"
                                 for r in records).encode("utf-8"),
        "prompts.json": pretty(prompts),
    }
    manifest["sha256"] = {name: digest(content) for name, content in data.items()}
    data["MANIFEST.json"] = pretty(manifest)
    for name, content in data.items():
        path = OUT / name
        if args.export and not path.exists():
            with path.open("xb") as stream:
                stream.write(content)
        require(path.read_bytes() == content, name)
    print(f"Verified {len(records)} answers and {manifest['distinct_baselines']} unique baseline links.")


if __name__ == "__main__":
    main()
