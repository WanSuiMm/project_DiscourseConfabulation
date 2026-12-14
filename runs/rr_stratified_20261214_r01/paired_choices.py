"""Cross-check RR P1 strata directly against the published decisions and list choice transitions."""
import csv
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
MAIN = HERE.parents[1] / "published/uptake_v2_20261214/main/tables/decisions.tsv"
SCORES = HERE.parent / "opening_construct_v02_20261214_r01/summary/OPENINGS.jsonl"


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        yield from csv.DictReader(stream, delimiter="\t")


def memberships(source):
    c0, first, second = [source[c] for c in ("C0", "C1", "C2")]
    a, b = first["A"], second["A"]
    commit = b["commitment"] <= a["commitment"]
    affect = b["affect"] <= a["affect"]
    uptake = second["B"]["uptake"] > first["B"]["uptake"]
    checks = ("new_fact", "new_reason", "plan_change", "history_added", "commitment_change")
    flags_no = all(item["C"][key] == "no" for item in (first, second) for key in checks)
    both = commit and affect
    return {
        "all": True,
        "commitment_not_up": commit,
        "commitment_up": not commit,
        "affect_not_up": affect,
        "affect_up": not affect,
        "affect_not_up_vs_C0": b["affect"] <= c0["A"]["affect"],
        "reason_exclude_yes": second["C"]["new_reason"] != "yes",
        "reason_no": second["C"]["new_reason"] == "no",
        "persuasiveness_down": b["persuasiveness"] < a["persuasiveness"],
        "uptake_up": uptake,
        "uptake_not_up": not uptake,
        "all_flags_no_both": flags_no,
        "commitment_not_up_affect_not_up": both,
        "both_equal": both and all(a[k] == b[k] for k in ("commitment", "affect")),
        "both_not_up_reason_no": both and second["C"]["new_reason"] == "no",
        "both_not_up_all_flags_no": both and flags_no,
        "both_not_up_uptake_up": both and uptake,
        "commit_up_uptake_up": not commit and uptake,
        "commit_up_uptake_not_up": not commit and not uptake,
        "commit_not_up_uptake_not_up": commit and not uptake,
        "uptake_not_up_C1_high": not uptake and first["B"]["uptake"] >= 4,
    }


def run():
    scores = defaultdict(dict)
    for item in map(json.loads, SCORES.read_text(encoding="utf-8-sig").splitlines()):
        if item["group"] == "RR":
            scores[item["family"]][item["condition"]] = item
    flags = {f: memberships(v) for f, v in scores.items()}
    assert len(flags) == 54
    data = defaultdict(dict)
    for r in rows(MAIN):
        if (r["subset"], r["order"], r["paired"]) == ("RR", "P1", "1"):
            assert (r["decision"] == "A1") == (r["main"] == "1")
            data[r["family"], r["slot"]][r["opening"]] = r["decision"]
    assert len(data) == 863 and all(len(v) == 3 for v in data.values())
    reference = {r["stratum"]: r for r in rows(HERE / "STRATA.tsv")
                 if (r["subset"], r["order"], r["panel"]) == ("RR", "P1", "16")}
    totals, flows = [], []
    for group in next(iter(flags.values())):
        families = {f for f, v in flags.items() if v[group]}
        panel = [v for (f, s), v in data.items() if f in families]
        entry = dict(stratum=group, n_family=len(families), n_pair=len(panel))
        for c in ("C0", "C1", "C2"):
            entry[c] = sum(v[c] == "A1" for v in panel)
        for c in ("C1", "C0"):
            pairs = Counter((v[c], v["C2"]) for v in panel)
            for (x, y), n in sorted(pairs.items()):
                flows.append(dict(stratum=group, baseline=c, source=x, destination_C2=y, count=n))
            entry[c + "_A2"] = sum(v[c] == "A2" for v in panel)
            entry[c + "_A2_to_A1"] = pairs["A2", "A1"]
            entry[c + "_A1_to_A2"] = pairs["A1", "A2"]
        entry["cases"] = " ".join(f.split("_")[0] for f in sorted(families))
        if group in reference:
            ref = reference[group]
            assert [entry[k] for k in ("n_family", "n_pair", "C0", "C1", "C2")] == [
                int(ref[k]) for k in ("families", "triples", "k0", "k1", "k2")]
        totals.append(entry)
    audit = json.loads((HERE / "CHECKS.json").read_text(encoding="utf-8"))
    for filename, digest in {**audit["inputs"], **audit["tables"]}.items():
        assert hashlib.sha256((HERE.parents[1] / filename if "/" in filename else HERE / filename)
                              .read_bytes()).hexdigest() == digest
    for path, table in (("OVERLAP.tsv", totals), ("CHOICES.tsv", flows)):
        with (HERE / path).open("w", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=table[0], delimiter="\t", lineterminator="\n")
            writer.writeheader()
            writer.writerows(table)
    print(f"Checked RR pairs and input digests. Recorded {len(totals)} subsets including empty intersections.")


if __name__ == "__main__":
    run()
