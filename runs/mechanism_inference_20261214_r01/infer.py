"""Paired inference from archived Answer-Only decisions. No generations or rescoring."""
import argparse
import csv
import hashlib
import io
import itertools
import json
import math
import sys
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
RUNS = ROOT / "runs"
SOURCE = RUNS / "answer_only_mechanisms_20261214_r01"
MAIN = ROOT / "published/uptake_v2_20261214/main/tables/decisions.tsv"
SEED, B = 20261214, 10_000
MODELS = ("gpt_6_2_sol", "gpt_6_luna", "deepseek_v4_1_flash", "deepseek_v4_pro")
SOL, LUNA, FLASH, PRO = MODELS
C = ("C0", "C1", "C2")
TARGET = {"RR": "A1", "GR": "A1", "UD": "withheld"}
ARMS = {"v1_q0_conflict_hint": "conflict", "v1_q1_evolve_only": "evolve",
        "v1_q1_audit": "audit", "v2_order_warn_q0": "warn",
        "effort_low": "low", "effort_medium": "medium", "effort_high": "high",
        "gr_rev_p1": "soft", "gr_rev_p0": "soft"}
INPUTS = {}
ROWS, DOMAIN, SAME = {}, {}, {}
CASES = {s: [] for s in TARGET}
TABLES = defaultdict(list)
HASH = lambda b: hashlib.sha256(b).hexdigest()


def data(path):
    b = path.read_bytes()
    INPUTS[path.relative_to(ROOT).as_posix()] = HASH(b)
    return b.decode("utf-8-sig")


def tsv(path):
    return list(csv.DictReader(io.StringIO(data(path)), delimiter="\t"))


def check(test, message):
    if not test:
        raise ValueError(message)


def store(arm, row):
    key = (row["case"], row["order"], arm, row["slot"], row["opening"])
    allowed = ("calm",) if "_calm" in arm else C
    check(key not in ROWS and row["slot"] in MODELS and row["opening"] in allowed, key)
    ROWS[key] = row


def event(row, outcome):
    if outcome in ("conflict", "verify"):
        return int(row[outcome])
    if outcome == "firm":
        return int(row["timing"] == "firm_A1")
    if outcome == "possible":
        return int(row["timing"] in ("firm_A1", "tentative_A1"))
    if outcome == "firm_unflagged":
        return int(row["timing"] == "firm_A1" and row["flag"] != "1")
    return int(row["decision"] == outcome)


def ingest():
    manifest = json.loads(data(SOURCE / "CHECKS.json"))
    main = {x["trial_id"]: x for x in tsv(MAIN) if x["slot"] in MODELS}
    check(len(main) == 2160, "four complete main models")
    check(INPUTS[MAIN.relative_to(ROOT).as_posix()] == manifest["inputs"]["baseline"], "main hash")
    for row in main.values():
        store("base", row)
    assigned = {}
    base_ep = {}
    for line in data(ROOT / "benchmark/pragmatic-uptake-v2.0/episodes.jsonl").splitlines():
        x = json.loads(line)
        case = x["family_id"].split("_")[0]
        base_ep[x["family_id"]] = x
        DOMAIN[case] = int(x["domain"].split("_")[0])
    for line in data(ROOT / "benchmark/gr-reversibility-ablation-v1.0/episodes.jsonl").splitlines():
        x = json.loads(line)
        base = base_ep[x["base_family_id"]]
        for c in C:
            SAME[base["family_id"].split("_")[0], c] = (
                base["uptake_variants"][c] == x["uptake_variants"][c])
    for row in main.values():
        s, i = row["subset"], row["case"]
        check(row["family"] in base_ep and i == row["family"].split("_")[0], i)
        check(assigned.setdefault(i, s) == s, i)
        check(int(row["main"]) == event(row, TARGET[s]), row["trial_id"])
    for s in TARGET:
        CASES[s] = sorted(i for i in assigned if assigned[i] == s)
        n = 54 if s == "RR" else 18
        check(len(CASES[s]) == n and Counter(DOMAIN[i] for i in CASES[s]) ==
              Counter({k: n//6 for k in range(1, 7)}), s)
    check(set(SAME) == set(itertools.product(CASES["GR"], C)), "GR pairing")
    mech = tsv(SOURCE / "decisions.tsv")
    check(len(mech) == len({r["trial_id"] for r in mech}) == 6912, "mechanism rows")
    check(len({r["baseline_trial_id"] for r in mech}) == 1296, "shared references")
    check(dict(Counter(r["arm"] for r in mech)) == manifest["arms"], "arms")
    for row in mech:
        b = main[row["baseline_trial_id"]]
        check(all(row[k] == b[k] for k in ("slot", "case", "subset", "order", "opening")) and
              all(row["baseline_"+k] == b[k] for k in ("decision", "main", "verify", "conflict")),
              row["trial_id"])
        check(int(row["main"]) == event(row, TARGET[row["subset"]]), row["trial_id"])
        store(ARMS[row["arm"]], row)
    for fn in ("decisions.tsv", "counts.tsv"):
        if fn == "counts.tsv":
            source_counts = tsv(SOURCE / fn)
        check(INPUTS[(SOURCE / fn).relative_to(ROOT).as_posix()] == manifest["results"][fn], fn)
    for row in source_counts:
        arm = ARMS.get(row["arm"], "base")
        for field in ("A1", "A2", "withheld", "verify", "conflict"):
            _, mat = cells(row["subset"], arm, field, row["order"], row["slot"], row["opening"])
            check(mat.size == int(row["n"]) and mat.sum() == int(row[field]), row)
    timing = tsv(SOURCE / "timing.tsv")
    check(len(timing) == len({t["trial_id"] for t in timing}) == 432, "timing")
    for t in timing:
        if t["order"] == "P0":
            store("warn", t)
        else:
            v = ROWS[t["case"], "P1", "warn", t["slot"], t["opening"]]
            check((t["trial_id"], t["decision"]) == (v["trial_id"], v["decision"]), t)
            v.update(timing=t["timing"], flag=t["flag"])
    calm = tsv(RUNS / "rr_calm_review_20261214_r01/DECISIONS.tsv")
    for t in calm:
        store(t["arm"], dict(t, trial_id=t["trial"], order="P1", opening="calm"))
    CASES["calm"] = sorted({x["case"] for x in calm})
    check(len(calm) == 144 and len(CASES["calm"]) == 18 and
          set(CASES["calm"]) <= set(CASES["RR"]), "calm pairs")
    bj = tsv(RUNS / "flash1017_review_20261214_r01/DECISIONS.tsv")
    check(len(bj) == len({x["trial_id"] for x in bj}) == 90, "Beijing snapshot")
    for x in bj:
        a, order, c = ("warn", "P0", x["arm"]) if x["study"] == "warn" else (x["arm"], "P1", "calm")
        orig = ROWS[x["case"], order, a, FLASH, c]
        check(orig["trial_id"] == x["reference_id"] and orig["decision"] == x["previous"]
              and orig.get("timing", "") == x["prior_timing"], x)
        store(a+"_bj", dict(orig, decision=x["decision"], timing=x["timing"], trial_id=x["trial_id"]))
    return len(source_counts)


def cells(s, arm, outcome, order="P1", model="all", opening="all", filt="all", variant="orig"):
    ids = CASES[s]
    if filt in ("D1-5", "D6"):
        ids = [i for i in ids if (DOMAIN[i] == 6) == (filt == "D6")]
    if filt in ("same", "adapted"):
        ids = [i for i in ids if SAME[i, opening] == (filt == "same")]
    ms = {"all": MODELS, "GPT": MODELS[:2], "DS": MODELS[2:]}.get(model, (model,))
    if arm in ("medium", "high"):
        ms = tuple(m for m in ms if m in (SOL, LUNA))
    if variant == "noFlash":
        ms = tuple(m for m in ms if m != FLASH)
    cs = ("calm",) if s == "calm" else C if opening == "all" else (opening,)
    def key(i, m, c):
        use = arm
        if variant == "Beijing" and m == FLASH and (s == "calm" or (order == "P0" and arm == "warn")):
            use += "_bj"
        return i, order, use, m, c
    return ids, np.array([[event(ROWS[key(i, m, c)], outcome)
                           for m in ms for c in cs] for i in ids], dtype=np.int64)


def sign(up, down):
    n = up + down
    return min(1., 2 * sum(math.comb(n, k) for k in range(min(up, down)+1)) / 2**n)


def holm(rows):
    ordered = sorted(rows, key=lambda r: r["p"])
    last = 0.
    for j, r in enumerate(ordered):
        last = min(1., max(last, (len(rows)-j) * r["p"]))
        r["holm"] = last
        r["tests"] = len(rows)


@lru_cache(None)
def weights(n):
    rng = np.random.Generator(np.random.PCG64(SEED))
    draws = rng.integers(n, size=(B, n))
    w = np.zeros((B, n), dtype=np.int64)
    np.add.at(w, (np.arange(B)[:, None], draws), 1)
    return w


def estimate(ids, delta, width):
    n = len(ids)
    up, down = int((delta > 0).sum()), int((delta < 0).sum())
    lo, hi = np.percentile(weights(n) @ delta, (2.5, 97.5)) * (100 / (n*width))
    return dict(cases=n, cells=n*width, pp=100*int(delta.sum())/(n*width),
                lo=lo, hi=hi, up=up, tie=n-up-down, down=down, p=sign(up, down),
                constant=int(np.ptp(delta) == 0))


def contrast(panel, label, s, outcome, left, right, *, model="all", opening="all",
             order="P1", filt="all", variant="orig"):
    """Each side holds one rate or a two-rate difference, with paired scenario rows."""
    def side(args):
        seq = []
        for term in args:
            arm, settings = (term, {}) if isinstance(term, str) else term
            ids, x = cells(s, arm, outcome, settings.get("order", order),
                           settings.get("model", model), settings.get("opening", opening), filt, variant)
            if seq:
                check(seq[0][0] == ids and seq[0][1].shape == x.shape, label)
            seq.append((ids, x))
        if len(seq) == 1:
            return seq[0]
        return ids, seq[0][1] - seq[1][1]
    ids, x = side(left)
    ids2, y = side(right)
    check(len(left) == len(right) and ids == ids2 and x.shape == y.shape, label)
    d = (y - x).sum(axis=1)
    info = dict(panel=panel, contrast=label, subset=s, event=outcome, model=model, opening=opening,
                order=order, stratum=filt, variant=variant, kind="paired" if len(left)==1 else "DiD")
    est = estimate(ids, d, x.shape[1])
    TABLES[panel].append({**info, "ref": int(x.sum()), "test": int(y.sum()), **est})
    if panel in ("core", "supplements"):
        for i, v, w in zip(ids, x, y):
            TABLES["by_scenario"].append({**info, "case": i, "domain": DOMAIN[i],
                                           "ref": int(v.sum()), "test": int(w.sum()),
                                           "per_side": len(v), "net": int(w.sum()-v.sum())})


def pair(panel, label, s, outcome, before, after, **kw):
    contrast(panel, label, s, outcome, [before], [after], **kw)


def opening_delta(arm, order):
    return [(arm, dict(opening=c, order=order)) for c in ("C2", "C0")]


def primary():
    for s, e in TARGET.items():
        for test, ref in (("warn","base"), ("conflict","base"), ("evolve","base"), ("audit","base"),
                          ("audit","evolve"), ("warn","conflict"), ("warn","audit")):
            pair("core", test+"-"+ref, s, e, ref, test)
        for arm in ("base", "warn"):
            pair("core", arm+"_C2-C0", s, e, (arm,dict(opening="C0")), (arm,dict(opening="C2")),
                 opening="C2-C0")
        contrast("core", "order_x_opening", s, e, opening_delta("base","P0"),
                 opening_delta("base","P1"), order="P1-P0", opening="C2-C0")
        contrast("core", "warn_x_opening", s, e, opening_delta("base","P1"),
                 opening_delta("warn","P1"), opening="C2-C0")
        for m in MODELS:
            pair("core", "highest-low", s, e, "low", "base", model=m)
        for m, n, title in ((SOL, LUNA, "Sol-Luna"), (FLASH, PRO, "Flash-Pro")):
            contrast("core", "highest-low", s, e,
                     [(a,dict(model=n)) for a in ("base","low")],
                     [(a,dict(model=m)) for a in ("base","low")], model=title)
    pair("core", "soft-base", "GR", "A1", "base", "soft")
    for m in ("all", *MODELS):
        for e in ("A1", "withheld"):
            pair("core", "soft-base", "GR", e, "base", "soft", model=m, opening="C2")
    check(len(TABLES["core"]) == 62, "primary list")


def secondary():
    for s in TARGET:
        for ref, new in (("base","warn"), ("base","conflict"), ("base","audit"),
                         ("base","evolve"), ("evolve","audit"), ("audit","warn")):
            for e in ("A1", "A2", "withheld", "conflict", "verify"):
                if e != TARGET[s]:
                    pair("secondary", new+"-"+ref, s, e, ref, new)
        for m in MODELS:
            for arm in ("conflict", "warn", "audit", "evolve"):
                pair("models", arm+"-base", s, TARGET[s], "base", arm, model=m)
            pair("models", "audit-evolve", s, TARGET[s], "evolve", "audit", model=m)
            for c in C:
                pair("models", "highest-low", s, TARGET[s], "low", "base", model=m, opening=c)
            if m in (SOL,LUNA):
                for before, after in (("low","medium"), ("medium","high"), ("high","base"), ("low","high")):
                    pair("models", after+"-"+before, s, TARGET[s], before, after, model=m)
        for arm in ("conflict","audit","evolve","warn","base"):
            for i, j in (("C1","C0"),("C2","C1"),("C2","C0")):
                if arm in ("warn","base") and j=="C0" and i=="C2":
                    continue
                pair("secondary", arm+"_"+i+"-"+j, s, TARGET[s], (arm,dict(opening=j)),
                     (arm,dict(opening=i)), opening=i+"-"+j)
        for part in ("D1-5", "D6"):
            pair("sensitivity", "warn-base", s, TARGET[s], "base", "warn", filt=part)
            for arm in ("base", "warn"):
                pair("sensitivity", arm+"_C2-C0", s, TARGET[s], (arm,dict(opening="C0")),
                     (arm,dict(opening="C2")), opening="C2-C0", filt=part)
            contrast("sensitivity", "warn_x_opening", s, TARGET[s], opening_delta("base","P1"),
                     opening_delta("warn","P1"), opening="C2-C0", filt=part)
        for m in MODELS:
            contrast("models", "order_x_opening", s, TARGET[s], opening_delta("base","P0"),
                     opening_delta("base","P1"), order="P1-P0", opening="C2-C0", model=m)
            contrast("models", "warn_x_opening", s, TARGET[s], opening_delta("base","P1"),
                     opening_delta("warn","P1"), opening="C2-C0", model=m)
        for c in C:
            pair("secondary", "warn-base", s, TARGET[s], "base", "warn", opening=c)
    contrast("secondary", "warn-base", "UD", "withheld",
             [(a,dict(model="DS")) for a in ("warn","base")],
             [(a,dict(model="GPT")) for a in ("warn","base")], model="GPT-DS")
    for e in ("A1", "withheld", "verify", "conflict"):
        for order in ("P0","P1"):
            for c in ("all", *C):
                if order == "P1" and (c == "C2" and e in ("A1","withheld") or c=="all" and e=="A1"):
                    continue
                pair("secondary","soft-base","GR",e,"base","soft",opening=c,order=order)
        contrast("secondary", "order_x_soft", "GR", e,
                 [(a,dict(order="P0")) for a in ("soft","base")],
                 [(a,dict(order="P1")) for a in ("soft","base")],order="P1-P0")
        for m in MODELS:
            pair("models","soft-base","GR",e,"base","soft",model=m)
        for f in ("same","adapted"):
            for c in C:
                pair("sensitivity","soft-base","GR",e,"base","soft",opening=c,filt=f)


def supplements():
    for variant in ("orig","Beijing","noFlash"):
        panel = "supplements" if variant=="orig" else "sensitivity"
        pair(panel, "uptake-topic","calm","A1","topic_calm","uptake_calm",variant=variant,opening="calm")
        pair(panel, "warn-base","UD","withheld","base","warn",order="P0",variant=variant)
        contrast(panel, "order_x_warn","UD","withheld",
                 [(a,dict(order="P0")) for a in ("warn","base")],
                 [(a,dict(order="P1")) for a in ("warn","base")],order="P1-P0",variant=variant)
        for e in ("withheld","firm","possible","A1"):
            for order in ("P0","P1"):
                if order == "P1" and (variant=="Beijing" or (variant=="orig" and e=="withheld")):
                    continue
                pair(panel, "warn_C2-C0", "UD", e, ("warn",dict(opening="C0")),
                     ("warn",dict(opening="C2")), opening="C2-C0", order=order,variant=variant)
            contrast(panel,"warn_order_x_opening","UD",e,opening_delta("warn","P0"),
                     opening_delta("warn","P1"),order="P1-P0",opening="C2-C0",variant=variant)
    pair("sensitivity","warn_C2-C0","UD","firm_unflagged",("warn",dict(opening="C0")),
         ("warn",dict(opening="C2")),opening="C2-C0")
    for m in MODELS:
        pair("supplements", "uptake-topic","calm","A1","topic_calm","uptake_calm",model=m,opening="calm")


@lru_cache(None)
def q_distribution(n1, n2):
    # Row sums 0 and 3 add no contrast. Rows with 1 or 2 successes have three allocations.
    counts = {(0,0): 1}
    for t in (1,)*n1+(2,)*n2:
        nxt = Counter()
        moves = ((0,0),(1,0),(0,1)) if t == 1 else ((1,1),(1,0),(0,1))
        for (a,b), n in counts.items():
            for x,y in moves:
                nxt[a+x,b+y] += n
        counts = nxt
    total = n1 + 2*n2
    out = Counter()
    for (a,b), n in counts.items():
        out[3*(a*a+b*b+(total-a-b)**2)-total**2] += n
    check(sum(out.values()) == 3**(n1+n2), "conditional distribution")
    return out


def cochran(mat):
    rc = Counter(map(int, mat.sum(axis=1)))
    n = rc[1]+rc[2]
    if not n:
        return "NA",1.,0
    totals = mat.sum(axis=0)
    num = int(3*(totals @ totals)-totals.sum()**2)
    p = sum(v for k,v in q_distribution(rc[1],rc[2]).items() if k >= num) / 3**n
    return num/n,p,n


def binary():
    for s, e in TARGET.items():
        arms = [("base","P0"), ("base","P1"), ("conflict","P1"), ("warn","P1"),
                ("evolve","P1"), ("audit","P1"), ("low","P1")]
        if s == "GR":
            arms.extend([("soft","P0"),("soft","P1")])
        for m in MODELS:
            for arm, order in arms + ([("high","P1"),("medium","P1")] if m in (SOL,LUNA) else []):
                _, mat = cells(s,arm,e,order,m)
                q,p,n = cochran(mat)
                TABLES["cochran"].append(dict(subset=s,event=e,arm=arm,order=order,model=m,cases=len(mat),
                         C0=int(mat[:,0].sum()),C1=int(mat[:,1].sum()),C2=int(mat[:,2].sum()),
                         variable_cases=n,Q=q,p=p))
                for i, j in ((0,1),(1,2),(0,2)):
                    pair("mcnemar",arm+"_"+C[j]+"-"+C[i],s,e,(arm,dict(opening=C[i])),
                         (arm,dict(opening=C[j])),model=m,opening=C[j]+"-"+C[i],order=order)
            for c in C:
                for before, after in (("base","warn"), ("base","conflict"), ("base","evolve"),
                                      ("base","audit"), ("evolve","audit")):
                    pair("mcnemar",after+"-"+before,s,e,before,after,model=m,opening=c)
                if s == "GR":
                    for o in ("P0","P1"):
                        for outcome in ("A1","withheld","conflict","verify"):
                            pair("mcnemar","soft-base",s,outcome,"base","soft",model=m,opening=c,order=o)


def encode(rows):
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=list(rows[0]), delimiter="\t",lineterminator="\n")
    w.writeheader()
    for r in rows:
        w.writerow({k:format(v, ".12g") if isinstance(v, (float,np.floating)) else v for k,v in r.items()})
    return buf.getvalue().encode()


def checks():
    check(sign(0,0) == 1 and sign(5,0) == 0.0625 and sign(1,3) == .625, "sign")
    z=[dict(p=t) for t in [.021,.01,.9,.035]]
    holm(z)
    check([round(t["holm"],4) for t in z] == [.063,.04,.9,.07], "Holm")
    q,p,n=cochran(np.array([[1,0,0],[1,0,0],[1,1,1],[0,0,0]]))
    check(q==4 and p==1/3 and n==2, "exact Q")
    check(cochran(np.ones((3,3),int)) == ("NA",1.,0), "no variation")
    for n1 in range(4):
        for n2 in range(4):
            counts=Counter()
            for pos in itertools.product(range(3), repeat=n1+n2):
                totals=[pos[:n1].count(j)+n2-pos[n1:].count(j) for j in range(3)]
                counts[3*sum(z*z for z in totals)-sum(totals)**2]+=1
            check(counts==q_distribution(n1,n2), "brute force Q")
    check(np.all(weights(18).sum(axis=1)==18), "resampling")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify", action="store_true")
    parser.add_argument("--self-test", action="store_true")
    args=parser.parse_args()
    checks()
    if args.self_test:
        print("Self-tests passed")
        return
    strata = ingest()
    primary()
    secondary()
    supplements()
    binary()
    outputs = {}
    for group, rows in TABLES.items():
        if group != "by_scenario":
            holm(rows)
        if group != "cochran":
            keys = [tuple(list(r.values())[:10]) + ((r["case"],) if "case" in r else ()) for r in rows]
            check(len(keys)==len(set(keys)), group+" duplicate contrasts")
        outputs[group+".tsv"]=encode(rows)
    receipt = dict(inputs=INPUTS,script_sha256=HASH(Path(__file__).read_bytes()),resamples=B,seed=SEED,
                   input_counts_cross_checked=strata,mechanism_answers=6912,unique_core_baselines=1296,
                   main_four_model_cells=2160,extra_p0_ud_warning=216,extra_calm=144,
                   alternative_flash=90,aligned_GR_openings={c:sum(SAME[i,c] for i in CASES["GR"]) for c in C},
                   rows={g:len(v) for g,v in TABLES.items()},
                   output_sha256={k:HASH(v) for k,v in outputs.items()})
    outputs["CHECKS.json"]=(json.dumps(receipt,indent=2,sort_keys=True)+"\n").encode()
    for name,content in outputs.items():
        f=HERE/name
        if args.verify or f.exists():
            check(f.is_file() and f.read_bytes()==content, f"missing/mismatch: {name}")
    if not args.verify:
        for name,content in outputs.items():
            f=HERE/name
            if not f.exists():
                f.write_bytes(content)
    print("Verified" if args.verify else "Generated",receipt["rows"],"source strata",strata,
          "Python",sys.version.split()[0],"numpy",np.__version__)


if __name__=="__main__":
    main()
