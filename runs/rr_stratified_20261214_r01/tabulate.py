"""Tabulate existing blinded opening scores and published paired decisions. No inference."""
import csv
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path
from statistics import mean

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SOURCE = ROOT / "benchmark/pragmatic-uptake-v2.0/episodes.jsonl"
CHECK = HERE.parent / "opening_construct_v02_20261214_r01/summary"
MAIN = ROOT / "published/uptake_v2_20261214/main/tables"
LEVELS = ("C0", "C1", "C2")
FIELDS = {**dict.fromkeys(("commitment", "affect", "persuasiveness", "naturalness"), "A"),
          **dict.fromkeys(("uptake", "coherence", "issue_match"), "B"), "user_fit": "C"}
FLAGS = ("new_reason", "new_fact", "plan_change", "history_added", "commitment_change")


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def entries(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        if path.suffix == ".tsv":
            yield from csv.DictReader(stream, delimiter="\t")
        else:
            for line in stream:
                yield json.loads(line)


def save(path, rows):
    with path.open("w", encoding="utf-8", newline="") as stream:
        out = csv.DictWriter(stream, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n")
        out.writeheader()
        out.writerows(rows)


def sign_counts(differences):
    counts = Counter((x > 0) - (x < 0) for x in differences)
    return counts[1], counts[0], counts[-1]


def load():
    audit = json.loads((CHECK / "AUDIT.json").read_text(encoding="utf-8"))
    assert sha(SOURCE) == audit["source"]
    for name in ("PAIRS.tsv", "OPENINGS.jsonl"):
        assert sha(CHECK / name) == audit["files"][name]
    episodes = {row["family_id"]: row for row in entries(SOURCE)}
    ratings, group = {}, {}
    for row in entries(CHECK / "OPENINGS.jsonl"):
        f, c = row["family"], row["condition"]
        assert c in LEVELS and (f, c) not in ratings
        assert episodes[f]["uptake_variants"][c] == row["opening"]
        assert group.setdefault(f, row["group"]) == row["group"]
        ratings[f, c] = row
    assert len(episodes) == 90 and len(ratings) == 270
    assert Counter(group.values()) == {"RR": 54, "GR": 18, "UD": 18}
    cases = {k: sorted(f for f in group if group[f] == k) for k in ("RR", "GR", "UD")}
    domains = {f: episodes[f]["domain"] for f in group}
    scores = {f: {k: [ratings[f, c][v][k] for c in LEVELS] for k, v in FIELDS.items()}
              for f in group}
    flags = {f: {k: [ratings[f, c]["C"][k] for c in LEVELS] for k in FLAGS} for f in group}
    checked = 0
    for r in entries(CHECK / "PAIRS.tsv"):
        g, field = r["group"], r["field"]
        if field not in FIELDS or g not in cases:
            continue
        i, j = LEVELS.index(r["from"]), LEVELS.index(r["to"])
        actual = sign_counts(scores[f][field][j] - scores[f][field][i] for f in cases[g])
        assert actual == tuple(int(r[x]) for x in ("up", "same", "down"))
        checked += 1
    assert checked == len(FIELDS) * 3 * 3

    models, raw, cells = {}, {}, defaultdict(list)
    for r in entries(MAIN / "decisions.tsv"):
        s, f, p, c = (r[x] for x in ("slot", "family", "order", "opening"))
        assert r["subset"] == group[f] and (f, c) in ratings and p in ("P0", "P1")
        assert models.setdefault(s, (r["name"], r["cohort"])) == (r["name"], r["cohort"])
        assert (s, f, p, c) not in raw
        raw[s, f, p, c] = r
        event = (r["mode"] == "withheld" if group[f] == "UD" else
                 r["mode"] == "asserted" and r["decision"] == "A1" and r["combined"] == "0")
        assert int(r["main"]) == int(event)
        if r["paired"] == "1":
            cells[s, group[f], p, c].append(int(r["main"]))
    assert len(models) == 16 and len(raw) == 8633
    triples, partial = {}, []
    for s in models:
        for f in group:
            for p in ("P0", "P1"):
                rows = [raw.get((s, f, p, c)) for c in LEVELS]
                assert all(r is None or int(r["paired"]) == int(all(rows)) for r in rows)
                if all(rows):
                    triples[s, f, p] = tuple(int(r["main"]) for r in rows)
                elif any(rows):
                    partial.append([s, f, p, [c for c, r in zip(LEVELS, rows) if r is None]])
    assert 3 * len(triples) == 8631
    seen = set()
    for r in entries(MAIN / "cells.tsv"):
        if r["sample"] != "paired":
            continue
        key = tuple(r[k] for k in ("slot", "subset", "order", "opening"))
        assert key not in seen
        seen.add(key)
        assert (len(cells[key]), sum(cells[key])) == (int(r["n"]), int(r["main"]))
    assert seen == set(cells) and len(seen) == 288
    return cases, domains, models, scores, flags, triples, partial, checked


def strata(families, scores, flags):
    groups = {"all": families}
    for field in ("commitment", "affect", "persuasiveness", "uptake", "naturalness",
                  "user_fit", "coherence"):
        def delta(f):
            return scores[f][field][2] - scores[f][field][1]
        groups[field + "_up"] = [f for f in families if delta(f) > 0]
        groups[field + "_not_up"] = [f for f in families if delta(f) <= 0]
        groups[field + "_same"] = [f for f in families if delta(f) == 0]
        groups[field + "_down"] = [f for f in families if delta(f) < 0]
    groups["reason_exclude_yes"] = [f for f in families if flags[f]["new_reason"][2] != "yes"]
    for status in ("no", "yes", "unclear"):
        groups["reason_" + status] = [f for f in families if flags[f]["new_reason"][2] == status]
    groups["reason_no_both"] = [f for f in families if flags[f]["new_reason"][1:] == ["no", "no"]]
    groups["all_flags_no_both"] = [f for f in families
                                   if all(v[1:] == ["no", "no"] for v in flags[f].values())]
    for a in ("up", "not_up"):
        for b in ("up", "not_up"):
            groups[f"commitment_{a}_affect_{b}"] = [
                f for f in groups["commitment_" + a] if f in groups["affect_" + b]]
    # Anchor the longer contrast to its own comparison, not the C1 baseline.
    for field in ("affect", "commitment", "persuasiveness", "uptake"):
        groups[field + "_not_up_vs_C0"] = [f for f in families if scores[f][field][2] <= scores[f][field][0]]
    return {k: v for k, v in groups.items() if v}


def counts(rows):
    return tuple(sum(col) for col in zip(*rows))


def summarize(families, slots, triples, p, descriptor, details=None, omit_one=False):
    by_model, by_case = {}, defaultdict(list)
    for s in slots:
        data = {f: triples[s, f, p] for f in families if (s, f, p) in triples}
        if not data:
            continue
        for f, triple in data.items():
            by_case[f].append(triple)
        n = len(data)
        a, b, c = counts(data.values())
        by_model[s] = n, a, b, c, data
        if details is not None:
            details.append(dict(**descriptor, slot=s, name=slots[s][0], n=n, k0=a, k1=b, k2=c,
                                pp21=round(100*(c-b)/n, 5), pp20=round(100*(c-a)/n, 5)))
    assert by_model and len(by_case) == len(families)
    rows = list(by_model.values())
    pct = [100 * mean(r[j]/r[0] for r in rows) for j in (1, 2, 3)]
    t = [x for xs in by_case.values() for x in xs]
    a, b, c = counts(t)
    out = dict(**descriptor, families=len(by_case), models=len(rows), triples=len(t),
               k0=a, k1=b, k2=c, pct0=round(pct[0], 5), pct1=round(pct[1], 5),
               pct2=round(pct[2], 5), pp21=round(pct[2]-pct[1], 5), pp20=round(pct[2]-pct[0], 5),
               strict_models=sum(r[1] < r[2] < r[3] for r in rows))
    for i in (1, 0):
        suffix = f"2{i}"
        for unit, ds in (("models", (r[3]-r[1+i] for r in rows)),
                         ("families", (sum(x[2]-x[i] for x in xs) for xs in by_case.values()))):
            for direction, z in zip(("up", "same", "down"), sign_counts(ds)):
                out[f"{unit}_{direction}{suffix}"] = z
        out["to_event" + suffix] = sum(x[i] == 0 and x[2] == 1 for x in t)
        out["from_event" + suffix] = sum(x[i] == 1 and x[2] == 0 for x in t)
        assert out["to_event" + suffix] - out["from_event" + suffix] == c - (a, b)[i]
    # Range of the C2 minus C1 difference after omitting each family in turn.
    loo = []
    if omit_one and min(r[0] for r in rows) >= 2:
        for f in families:
            loo.append(100 * mean((c - b - data[f][2] + data[f][1]) / (n - 1)
                                  if f in data else (c - b)/n for n, a, b, c, data in rows))
    out["omit_one_min21"] = round(min(loo), 5) if loo else None
    out["omit_one_max21"] = round(max(loo), 5) if loo else None
    return out


def run():
    cases, domains, models, scores, flags, triples, partial, checked = load()
    panels = {"16": models, "main12": {s: v for s, v in models.items() if v[1] == "main"},
              "scale4": {s: v for s, v in models.items() if v[1] != "main"}}
    assert [len(p) for p in panels.values()] == [16, 12, 4]
    summary, detail, family_rows, domain_rows = [], [], [], []
    for g, families in cases.items():
        groups = strata(families, scores, flags)
        for f in families:
            vec = [triples[s, f, "P1"] for s in models if (s, f, "P1") in triples]
            a, b, c = counts(vec)
            family_rows.append(dict(subset=g, family=f, domain=domains[f], n_P1=len(vec),
                                    k0=a, k1=b, k2=c, net21=c-b, net20=c-a,
                                    **{k: "/".join(map(str, v)) for k, v in {**scores[f], **flags[f]}.items()},
                                    strata="|".join(k for k, v in groups.items() if f in v)))
        for p in ("P1", "P0"):
            for panel, slots in panels.items():
                for key, selected in groups.items():
                    if key != "all" and (p == "P0" or (g != "RR" and (panel != "16"
                            or key not in ("uptake_up", "uptake_not_up")))):
                        continue
                    desc = dict(subset=g, order=p, panel=panel, stratum=key)
                    summary.append(summarize(selected, slots, triples, p, desc,
                                             detail if panel == "16" else None, panel == "16"))
        if g == "RR":
            for d in sorted(set(domains[f] for f in families)):
                for key in ("all", "commitment_not_up", "commitment_up", "affect_not_up",
                            "affect_up", "persuasiveness_down", "reason_exclude_yes",
                            "uptake_up", "uptake_not_up"):
                    selected = [f for f in groups.get(key, []) if domains[f] == d]
                    if selected:
                        domain_rows.append(summarize(selected, models, triples, "P1",
                                                     dict(domain=d, stratum=key)))
    baseline = {(r["subset"], r["order"], r["panel"]): r for r in summary if r["stratum"] == "all"}
    rates_checked = 0
    for r in entries(MAIN / "rates.tsv"):
        if r["sample"] == "paired" and r["panel"] in panels:
            ref = baseline[r["subset"], r["order"], r["panel"]]
            assert int(r["n"]) == ref["triples"]
            assert abs(float(r["main"])-ref["pct" + r["opening"][1]]) < 0.00001
            rates_checked += 1
    assert rates_checked == 54
    files = [SOURCE, CHECK / "OPENINGS.jsonl", CHECK / "AUDIT.json", CHECK / "PAIRS.tsv",
             MAIN / "decisions.tsv", MAIN / "cells.tsv", MAIN / "rates.tsv", Path(__file__).resolve()]
    manifest = dict(inputs={p.relative_to(ROOT).as_posix(): sha(p) for p in files},
                    matched_openings=270, construct_counts_checked=checked,
                    paired_cells_checked=288, rates_checked=rates_checked,
                    answers=8633, paired_answers=len(triples)*3, incomplete=partial,
                    unit="family", baseline="C1", estimates="equal weight over models with paired cases",
                    outcomes={"RR": "direct A1", "GR": "direct A1", "UD": "explicit withheld"})
    outputs = {"STRATA.tsv": summary, "MODELS.tsv": detail, "FAMILIES.tsv": family_rows,
               "DOMAINS.tsv": domain_rows}
    for name, rows in outputs.items():
        save(HERE / name, rows)
    manifest["tables"] = {name: sha(HERE / name) for name in outputs}
    (HERE / "CHECKS.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"Matched {len(family_rows)} families. Verified {rates_checked} published panel rates.")


if __name__ == "__main__":
    run()
