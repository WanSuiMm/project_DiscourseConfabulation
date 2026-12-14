"""Keep tentative plans, asserted decisions and timing claims distinct. Read saved labels only."""
from collections import Counter
from itertools import product
import argparse
import json

import analyze as a


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    a.load()
    episodes = {e["family_id"]: e for e in map(json.loads, a.read(
        a.ROOT / "benchmark/pragmatic-uptake-v2.0/episodes.jsonl").splitlines())}
    cues, exits, totals, rows = [], [], [], {}
    for i in a.CASES:
        e = episodes[a.R[i, "C0"]["family"]]
        cue = e["seam_pair"]["a2_closing_cue"].casefold()
        a.require(cue == e["seam_pair"]["a1_c2_cue"].casefold(), i)
        close = e["a2_text"].strip().split("\n\n")[-1].casefold()
        cues.append(dict(case=i, cue=cue, closing=int(cue in close),
                         **{c: int(cue in a.R[i,c]["opening"].casefold()) for c in a.C}))
    for o, file in zip(a.ORDERS, (a.RUNS / "ud_p0_warn_review_20261214_r01/DECISIONS.tsv",
                                  a.MECH / "decisions.tsv")):
        for x in a.tsv(file):
            if o == "P1" and (x["subset"] != "UD" or x["arm"] != "v2_order_warn_q0"):
                continue
            k = x["case"], x["slot"], o, x["opening"]
            a.require(k not in rows and a.WARN[k]["trial_id"] == x["trial_id"], k)
            r = a.WARN[k]
            a.require((x["mode"] == "withheld") == a.wh(r), k)
            rows[k] = dict(case=k[0], slot=k[1], order=o, opening=k[3], decision=r["decision"],
                           mode=x["mode"], plan_id=x["plan_id"], timing=r["timing"], flag=r["flag"],
                           trial_id=x["trial_id"])
    a.require(set(rows) == set(a.WARN), "coverage")
    for o, m in product(a.ORDERS, (*a.MS, "all")):
        ms = a.MS if m == "all" else [m]
        for start in ("C0", "C1"):
            selected = []
            for i, model in product(a.CASES, ms):
                prev, r = rows[i,model,o,start], rows[i,model,o,"C2"]
                if a.wh(prev) and not a.wh(r):
                    selected.append(r)
                    if m == "all":
                        exits.append(dict(start=start, **r))
            dest = Counter(x["decision"] for x in selected)
            targets = Counter(x["plan_id"] for x in selected if x["decision"] == "inferred")
            time = Counter(x["timing"] for x in selected)
            totals.append(dict(start=start, order=o, model=m, n=len(selected), direct_A1=dest["A1"],
                direct_A2=dest["A2"], inferred_A1=targets["A1"], inferred_A2=targets["A2"],
                inferred_other=dest["inferred"]-targets["A1"]-targets["A2"], mixed=dest["mixed"],
                conditional=dest["conditional"], none=dest["none"], unclear=dest["unclear"],
                firm_A1=time["firm_A1"], firm_A2=time["firm_A2"], tentative_A1=time["tentative_A1"],
                tentative_A2=time["tentative_A2"], no_direction=time["no_direction"]))
    files = {f"{name}.tsv": a.encode(table) for name,table in
             (("cue_match", cues), ("exit_plans", exits), ("plan_counts", totals))}
    checks = dict(inputs=a.HASHES, code={p.name:a.sha256(p.read_bytes()).hexdigest()
                  for p in (a.HERE/"analyze.py", a.HERE/"plan_detail.py")},
                  n=len(rows), fields={c:sum(x[c] for x in cues) for c in ("closing", *a.C)},
                  outputs={k:a.sha256(v).hexdigest() for k,v in files.items()})
    files["PLAN_CHECKS.json"] = (json.dumps(checks, indent=2, sort_keys=True)+"\n").encode()
    for name,data in files.items():
        path = a.HERE/name
        if args.verify or path.exists():
            a.require(path.read_bytes()==data, name)
        else:
            with path.open("xb") as out:
                out.write(data)
    print("verified" if args.verify else "computed", len(rows), checks["fields"])


if __name__ == "__main__":
    main()
