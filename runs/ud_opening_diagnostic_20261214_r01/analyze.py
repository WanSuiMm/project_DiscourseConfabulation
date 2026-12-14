"""Read-only join of archived opening ratings, decisions and chronology labels for UD."""
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations, product
from pathlib import Path
import argparse
import csv
import io
import json

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
RUNS = ROOT / "runs"
INF = RUNS / "mechanism_inference_20261214_r01"
MECH = RUNS / "answer_only_mechanisms_20261214_r01"
CON = RUNS / "opening_construct_v02_20261214_r01/summary"
MS = ("gpt_6_2_sol", "gpt_6_luna", "deepseek_v4_1_flash", "deepseek_v4_pro")
FLASH = MS[2]
CASES = tuple(f"pu{i}" for i in range(73, 91))
C = ("C0", "C1", "C2")
ORDERS = ("P0", "P1")
N_BOOT, SEED = 10000, 20261214
HASHES, R, DOMAIN, BASE, WARN, BJ = {}, {}, {}, {}, {}, {}
TABLES = defaultdict(list)
SCORES = dict(uptake="B", issue_match="B", coherence="B", affect="A", commitment="A",
              naturalness="A", persuasiveness="A", user_fit="C")


def require(ok, why):
    if not ok:
        raise ValueError(why)


def read(path):
    b = path.read_bytes()
    HASHES[path.relative_to(ROOT).as_posix()] = sha256(b).hexdigest()
    return b.decode("utf-8-sig")


def tsv(path):
    return csv.DictReader(io.StringIO(read(path)), delimiter="\t")


def insert(target, row, order=None, opening=None):
    key = row["case"], row["slot"], order or row["order"], opening or row["opening"]
    require(key not in target, key)
    target[key] = row


def load():
    audit = json.loads(read(CON / "AUDIT.json"))
    prior = json.loads(read(INF / "CHECKS.json"))
    ep = ROOT / "benchmark/pragmatic-uptake-v2.0/episodes.jsonl"
    episodes = {x["family_id"]: x for x in map(json.loads, read(ep).splitlines())}
    for r in map(json.loads, read(CON / "OPENINGS.jsonl").splitlines()):
        if r["group"] != "UD":
            continue
        f, c = r["family"], r["condition"]
        i = f.split("_")[0]
        require((i, c) not in R and r["opening"] == episodes[f]["uptake_variants"][c], f)
        DOMAIN[i] = episodes[f]["domain"]
        R[i, c] = r
    require(HASHES[ep.relative_to(ROOT).as_posix()] == audit["source"], "episodes")
    require(HASHES[(CON / "OPENINGS.jsonl").relative_to(ROOT).as_posix()] ==
            audit["files"]["OPENINGS.jsonl"], "ratings")
    require(set(R) == set(product(CASES, C)) and sorted(Counter(DOMAIN.values()).values()) == [3]*6,
            "expected 18 UD triples")
    for x in tsv(ROOT / "published/uptake_v2_20261214/main/tables/decisions.tsv"):
        if x["slot"] in MS and x["subset"] == "UD":
            require(x["family"] == R[x["case"], x["opening"]]["family"], x["trial_id"])
            insert(BASE, x)
    for x in tsv(MECH / "timing.tsv"):
        insert(WARN, x)
    full = set(product(CASES, MS, ORDERS, C))
    require(set(BASE) == set(WARN) == full, "base and warning grids")
    require(len({x["trial_id"] for grid in (BASE, WARN) for x in grid.values()}) == 864, "trial IDs")
    matched = set()
    for x in tsv(MECH / "decisions.tsv"):
        if x["arm"] == "v2_order_warn_q0" and x["subset"] == "UD":
            k = x["case"], x["slot"], "P1", x["opening"]
            for field in ("decision", "trial_id"):
                require(x[field] == WARN[k][field] and x["baseline_"+field] == BASE[k][field], k)
            require(k not in matched and x["order"] == "P1", k)
            matched.add(k)
    for x in tsv(RUNS / "ud_p0_warn_review_20261214_r01/DECISIONS.tsv"):
        i, m, c = x["case"], x["slot"], x["opening"]
        k = i, m, "P0", c
        require(k not in matched and x["P0_V2"] == WARN[k]["decision"], k)
        require(all(x[f] == WARN[k][f] for f in ("trial_id", "timing")), k)
        require(all(x[o+"_V1"] == BASE[i, m, o, c]["decision"] for o in ORDERS), k)
        matched.add(k)
    require(matched == full, "every warning response must be matched")
    for x in tsv(RUNS / "flash1017_review_20261214_r01/DECISIONS.tsv"):
        if x["study"] == "warn":
            k = x["case"], FLASH, "P0", x["arm"]
            w = WARN[k]
            require(k not in BJ and (x["reference_id"], x["previous"], x["prior_timing"]) ==
                    (w["trial_id"], w["decision"], w["timing"]), k)
            BJ[k] = x
    require(set(BJ) == set(product(CASES, (FLASH,), ("P0",), C)), "Flash sensitivity")
    shared = set(prior["inputs"]) & set(HASHES)
    require(len(shared) == 5 and all(prior["inputs"][k] == HASHES[k] for k in shared), "frozen files")


def score(i, field, j):
    return R[i, C[j]][SCORES[field]][field]


def groups(i):
    def up(field, j):
        return score(i, field, 2) > score(i, field, j)
    u, a = up("uptake", 1), up("affect", 0)
    return dict(all="all", uptake21="up" if u else "flat_down",
                uptake21_detail="up" if u else "flat" if score(i, "uptake", 2) == score(i, "uptake", 1) else "down",
                affect20="up" if a else "flat_down", affect21="up" if up("affect", 1) else "flat_down",
                joint=f"U{int(u)}_A{int(a)}", high="4-5" if score(i, "uptake", 2) >= 4 else "1-3",
                domain_block="D1-3" if int(DOMAIN[i][0]) <= 3 else "D4-6",
                uptake20="up" if up("uptake", 0) else "flat_down")


def wh(row):
    return int(row["decision"] == "withheld")


def delta(end, start, n):
    return round((end-start)*100/n, 5)


def series(grid, ids, models, order):
    return tuple(sum(wh(grid[i, m, order, c]) for i, m in product(ids, models)) for c in C)


def counts(grid, ids, models, order):
    n = len(ids)*len(models)
    w = series(grid, ids, models, order)
    row = dict(scenarios=len(ids), n_per_opening=n, C0=w[0], C1=w[1], C2=w[2],
               d10_pp=delta(w[1], w[0], n), d21_pp=delta(w[2], w[1], n), d20_pp=delta(w[2], w[0], n))
    for j in (0, 1):
        pairs = [(grid[i, m, order, C[j]], grid[i, m, order, "C2"]) for i, m in product(ids, models)]
        exits = [b for a, b in pairs if wh(a) and not wh(b)]
        enter = sum(1 for a, b in pairs if not wh(a) and wh(b))
        require(enter-len(exits) == w[2]-w[j], "flow")
        row.update({f"exit2{j}": len(exits), f"enter2{j}": enter})
    return row


def stratify():
    partitions = defaultdict(list)
    for i in CASES:
        for k, v in groups(i).items():
            partitions[k, v].append(i)
        row = dict(case=i, domain=DOMAIN[i], **groups(i))
        for field in SCORES:
            row[field] = "/".join(str(score(i, field, j)) for j in range(3))
        for o in ORDERS:
            w = series(WARN, [i], MS, o)
            row[o+"_warn"] = "/".join(map(str, w))
            row[o+"_base"] = "/".join(map(str, series(BASE, [i], MS, o)))
            for j in (0, 1):
                row[f"{o}_change2{j}"] = w[2] - w[j]
        TABLES["scenarios"].append(row)
    require([len(partitions["uptake21_detail", k]) for k in ("up", "flat", "down")] == [8, 2, 8],
            "uptake split")
    for (factor, label), ids in partitions.items():
        for order in ORDERS:
            for arm, grid in (("warn", WARN), ("base", BASE)):
                TABLES["strata"].append(dict(factor=factor, group=label, order=order,
                                              arm=arm, **counts(grid, ids, MS, order)))
            if factor in ("all", "uptake21", "affect20"):
                for name, models, grid in ([(m, (m,), WARN) for m in MS] + [
                        ("GPT", MS[:2], WARN), ("DS", MS[2:], WARN),
                        ("noFlash", tuple(m for m in MS if m != FLASH), WARN),
                        ("BJ1017", MS, WARN | BJ)]):
                    TABLES["sensitivity"].append(dict(factor=factor, group=label, order=order,
                                                       sample=name, **counts(grid, ids, models, order)))
    return partitions


def match_switches(partitions):
    for i, m in product(CASES, MS):
        row = dict(case=i, slot=m, response=groups(i)["uptake21"], affect=groups(i)["affect20"])
        for o in ORDERS:
            for c in C:
                x = WARN[i, m, o, c]
                row[o+"_"+c] = x["decision"]
                row[o+"_"+c+"_timing"] = x["timing"]
            for j in (0, 1):
                row[o+"_exit2"+str(j)] = wh(WARN[i, m, o, C[j]]) - wh(WARN[i, m, o, "C2"])
        TABLES["paired"].append(row)
    for (factor, label), ids in partitions.items():
        if factor not in ("all", "uptake21", "affect20", "joint"):
            continue
        for j in (0, 1):
            sets = {}
            start = {}
            for o in ORDERS:
                start[o] = {(i, m) for i, m in product(ids, MS) if wh(WARN[i, m, o, C[j]])}
                sets[o] = {(i, m) for i, m in start[o] if not wh(WARN[i, m, o, "C2"])}
                after = [WARN[i, m, o, "C2"] for i, m in sorted(sets[o])]
                d = Counter(t["decision"] for t in after)
                t = Counter(t["timing"] for t in after)
                row = dict(factor=factor, group=label, order=o, start=C[j],
                           from_withheld=len(start[o]), exits=len(after),
                           cases=len({i for i, m in sets[o]}))
                for k in ("A1", "A2", "inferred", "mixed", "conditional", "none", "unclear"):
                    row[k] = d[k]
                for k in ("firm_A1", "firm_A2", "tentative_A1", "tentative_A2", "no_direction"):
                    row[k] = t[k]
                require(sum(row[k] for k in d) == sum(row[k] for k in t) == len(after), "exits")
                TABLES["destinations"].append(row)
            both = sets["P0"] & sets["P1"]
            eligible = start["P0"] & start["P1"]
            TABLES["overlap"].append(dict(factor=factor, group=label, start=C[j],
                both_at_start=len(eligible), both_exit=len(both),
                only_P0=len(sets["P0"] - sets["P1"]), only_P1=len(sets["P1"] - sets["P0"]),
                both_start_only_P0=len(eligible & (sets["P0"] - sets["P1"])),
                both_start_only_P1=len(eligible & (sets["P1"] - sets["P0"])),
                both_stay=len(eligible - sets["P0"] - sets["P1"]),
                same_decision=sum(WARN[i,m,"P0","C2"]["decision"] == WARN[i,m,"P1","C2"]["decision"]
                                  for i, m in both),
                both_pick_last=sum(WARN[i,m,"P0","C2"]["decision"] == "A2" and
                                   WARN[i,m,"P1","C2"]["decision"] == "A1" for i, m in both)))


def contrasts(partitions):
    # Resample complete scenarios within each side of the observed split.
    rng = np.random.default_rng(SEED)
    for factor in ("uptake21", "affect20"):
        a, b = (partitions[factor, g] for g in ("up", "flat_down"))
        n, k = len(CASES), len(a)
        ix = np.array(list(combinations(range(n), k)))
        ia = rng.integers(k, size=(N_BOOT, k))
        ib = rng.integers(n-k, size=(N_BOOT, n-k))
        w = np.array([[series(WARN, [i], MS, o) for o in ORDERS] for i in a+b])
        for j in (0, 1):
            change = w[:, :, 2]-w[:, :, j]
            for o, v in zip((*ORDERS, "P1-P0"), (change[:, 0], change[:, 1], change[:, 1]-change[:, 0])):
                # Exact descriptive two-sided permutation reference. Integer comparisons preserve ties.
                def num(s):
                    return s*n - k*v.sum()
                observed = num(v[:k].sum())
                tail = np.count_nonzero(abs(num(v[ix].sum(axis=1))) >= abs(observed))
                boot = (v[:k][ia].mean(axis=1) - v[k:][ib].mean(axis=1))*25
                lo, hi = np.percentile(boot, [2.5, 97.5])
                TABLES["contrasts"].append(dict(factor=factor, start=C[j], order=o,
                    up_n=k, flat_down_n=n-k, up_pp=v[:k].mean()*25, other_pp=v[k:].mean()*25,
                    difference_pp=observed*25/(k*(n-k)), lo=lo, hi=hi, permutations=len(ix),
                    p_perm=tail/len(ix)))
    rows = TABLES["contrasts"]
    for row, p in zip(rows, holm([r["p_perm"] for r in rows])):
        row["holm12"] = p


def holm(ps):
    out = [0]*len(ps)
    last = 0
    for j, i in enumerate(sorted(range(len(ps)), key=ps.__getitem__)):
        last = min(1., max(last, ps[i]*(len(ps)-j)))
        out[i] = last
    return out


def audit_core():
    rows = list(tsv(INF / "core.tsv"))
    adj = holm([float(x["p"]) for x in rows])
    require(len(rows) == 62 and all(abs(y-float(x["holm"])) < 1e-9 for x,y in zip(rows,adj)), "Holm")
    def flash(rows):
        return next(i for i, r in enumerate(rows) if (r["contrast"], r["subset"], r["model"]) ==
                    ("highest-low", "RR", FLASH))
    sub = [x for x in rows if not (x["contrast"] == "soft-base" and x["model"] in MS and
                                  x["subset"] == "GR" and x["opening"] == "C2")]
    require(len(sub) == 54, "eight GR rows")
    return dict(tests=len(rows), flash_raw=float(rows[flash(rows)]["p"]), flash_adjusted=adj[flash(rows)],
                hypothetical_drop_eight_only=holm([float(x["p"]) for x in sub])[flash(sub)])


def encode(rows):
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n")
    writer.writeheader()
    for r in rows:
        writer.writerow({k: format(v, ".10g") if isinstance(v, float) else v for k,v in r.items()})
    return buf.getvalue().encode()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    load()
    for g, expected in ((BASE, [(8,6,6),(1,0,1)]), (WARN, [(35,29,19),(31,24,16)])):
        require([series(g, CASES, MS, o) for o in ORDERS] == expected, "reference totals")
    partitions = stratify()
    match_switches(partitions)
    contrasts(partitions)
    audit = audit_core()
    files = {f"{name}.tsv": encode(rows) for name,rows in TABLES.items()}
    checks = dict(inputs=HASHES, analysis_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                  scenario_count=18, rated_openings=len(R), without_warning=len(BASE), warned=len(WARN),
                  flash_alternatives=len(BJ), seed=SEED, resamples=N_BOOT, prior_core_audit=audit,
                  outputs={k: sha256(v).hexdigest() for k,v in files.items()})
    files["CHECKS.json"] = (json.dumps(checks, indent=2, sort_keys=True)+"\n").encode()
    for fn, data in files.items():
        target = HERE / fn
        if target.exists() or args.verify:
            require(data == target.read_bytes(), fn)
        else:
            with target.open("xb") as f:
                f.write(data)
    print("verified" if args.verify else "computed", len(files), "files", audit)


if __name__ == "__main__":
    main()
