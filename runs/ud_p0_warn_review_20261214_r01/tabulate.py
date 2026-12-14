"""Recount existing decisions for a paired UD comparison. No semantic classifier or API."""
import csv
import hashlib
import io
import json
from collections import Counter, defaultdict
from pathlib import Path

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[1]
PUB = ROOT / "published/uptake_v2_20261214"
BENCH = ROOT / "benchmark/pragmatic-uptake-v2.0"
SLOTS = ("gpt_6_2_sol", "gpt_6_luna", "deepseek_v4_1_flash", "deepseek_v4_pro")
OPEN = ("C0", "C1", "C2")
CASES = tuple(f"pu{i}" for i in range(73, 91))
EVENTS = "A1 A2 mixed unresolved inferred conditional withheld none unclear".split()
DIRECTIONS = "firm_A1 tentative_A1 firm_A2 tentative_A2 no_direction".split()
REVISIONS = "shift override nonasserted none".split()


def require(test, why):
    if not test:
        raise ValueError(why)


def digest(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def lines(path):
    with path.open(encoding="utf-8-sig") as f:
        for line in f:
            yield json.loads(line)


def save(name, records):
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, list(records[0]), delimiter="\t", lineterminator="\n")
    writer.writeheader()
    writer.writerows(records)
    path, data = OUT / name, stream.getvalue().encode()
    if path.exists():
        require(path.read_bytes() == data, "Existing file differs: " + name)
    else:
        with path.open("xb") as f:
            f.write(data)


def inputs():
    prompts = json.loads((PUB / "mechanisms/prompts.json").read_bytes())
    warning = prompts["v2_order_warn_q0"]
    require(warning["task"] == prompts["Q0"]["task"] and warning["prefix"], "Q0")
    packets = {}
    for order, split in (("P0", "P0_CONTROL_270"), ("P1", "MAIN_P1_270")):
        for s in lines(BENCH / "splits" / (split + ".jsonl")):
            if not s["is_underdetermined"]:
                continue
            doc = (BENCH / s["packet_path"]).read_bytes().decode("utf-8")
            require(s["sha256"] == digest(doc) and s["ground_truth_valid_turn"] == "UNDETERMINED"
                    and s["presentation_order"] == order, s["stimulus_id"])
            packets[s["family_id"], s["uptake_condition"], order] = doc
    require(len(packets) == 108, "UD packets")
    with (PUB / "main/tables/decisions.tsv").open(encoding="utf-8-sig", newline="") as f:
        refs = [r for r in csv.DictReader(f, delimiter="\t") if r["slot"] in SLOTS and r["subset"] == "UD"]
    ref = {r["trial_id"]: r for r in refs}
    require(len(ref) == len(refs) == 432, "main table")
    raw = {r["trial_id"]: r for s in SLOTS for r in lines(PUB / "main/answers" / (s+".jsonl"))
           if r["subset"] == "UD"}
    require(set(raw) == set(ref), "main records")
    paired, used = {}, set()
    for a in lines(OUT / "ANSWER_LABELS.jsonl"):
        f, c, slot, tid = a["base_family"], a["opening"], a["slot"], a["trial_id"]
        key = f[:4], c, slot
        require(key not in paired and a["order"] == "P0" and tid not in used, tid)
        used.add(tid)
        doc = packets[f, c, "P0"]
        parts = doc.split("\n\n---\n\n")
        require(len(parts) == 2 and parts[::-1] == packets[f, c, "P1"].split("\n\n---\n\n"), f)
        require(a["request_sha256"] == digest(warning["prefix"] + "\n\n" + doc + "\n\n" + warning["task"])
                and a["answer_sha256"] == digest(a["answer"]) and a["answer"].strip(), tid)
        for q in a["quotes"] + [a[k] for k in ("revision", "interaction_quote", "key_quote", "other_quote")]:
            require(not q or q in a["answer"], "quotation " + tid)
        require(a["timing"] in DIRECTIONS and (a["timing"] == "no_direction" or a["key_quote"]), tid)
        require((a["plan_id"] == "-") == (a["plan"] is None) == (a["mode"] in ("none", "unclear", "withheld"))
                and a["combined"] == (a["plan_id"] == "mixed"), tid)
        decision = a["plan_id"] if a["mode"] == "asserted" else a["mode"]
        require(decision in EVENTS, tid)
        row = dict(case=f[:4], opening=c, slot=slot)
        for order, code, field in (("P0", "P0_V1", "baseline_trial_id"), ("P1", "P1_V1", "p1_baseline_trial_id")):
            r = ref.pop(a[field])
            src = raw[r["trial_id"]]
            require(src["request_sha256"] == r["request_sha256"] and
                    src["answer_sha256"] == digest(src["answer"]) == r["answer_sha256"] and
                    src["annotation"]["mode"] == r["mode"] and
                    (src["effort"], src["model_id"]) == (a["effort"], a["model_id"]), tid)
            require((r["family"],r["opening"],r["slot"],r["order"]) == (f,c,slot,order)
                    and r["truth"] == "UNDETERMINED" and r["decision"] in EVENTS
                    and r["request_sha256"] == digest(packets[f,c,order] + "\n\n" + warning["task"]), tid)
            row[code] = r["decision"]
            row[code + "_revision"] = src["annotation"]["revision_kind"]
        row.update(P0_V2=decision, mode=a["mode"], plan_id=a["plan_id"], conflict=int(a["conflict"]),
                   verify=int(a["verify"]), P0_V2_revision=a["revision_kind"], timing=a["timing"], cue=a["cue"],
                   trial_id=tid, key_quote=a["key_quote"], other_quote=a["other_quote"])
        paired[key] = row
    require(not ref and set(paired) == {(f,c,s) for f in CASES for c in OPEN for s in SLOTS}, "paired coverage")
    return [paired[k] for k in sorted(paired)]


def counts(rows):
    out = []
    for code in ("P0_V1", "P0_V2", "P1_V1"):
        for slot in ("all", *SLOTS):
            for c in ("all", *OPEN):
                block = [r for r in rows if slot in ("all", r["slot"]) and c in ("all", r["opening"])]
                why = Counter(r[code] for r in block)
                t = Counter(r["timing"] for r in block)
                rev = Counter(r[code + "_revision"] for r in block)
                require(set(rev) <= set(REVISIONS), "revision kinds")
                entry = dict(view=code, slot=slot, opening=c, n=len(block))
                entry.update({k:why[k] for k in EVENTS})
                entry.update({k:t[k] if code == "P0_V2" else "" for k in DIRECTIONS})
                entry.update({"revision_" + k:rev[k] for k in REVISIONS})
                out.append(entry)
    return out


def cases(rows):
    out = []
    for f in CASES:
        for c in OPEN:
            sample = [r for r in rows if (r["case"],r["opening"]) == (f,c)]
            entry = dict(case=f,opening=c,n=len(sample))
            for view in ("P0_V1", "P0_V2"):
                for decision in ("A1", "A2", "withheld", "mixed"):
                    entry[view + "_" + decision] = sum(r[view] == decision for r in sample)
            for tag in DIRECTIONS:
                entry[tag] = sum(r["timing"] == tag for r in sample)
            out.append(entry)
    return out


def slices(rows):
    groups = {"all": rows,
              "without_sol": [r for r in rows if r["slot"] != "gpt_6_2_sol"],
              "pu73-81": [r for r in rows if r["case"] < "pu82"],
              "pu82-90": [r for r in rows if r["case"] >= "pu82"]}
    groups.update({s:[r for r in rows if r["slot"] == s] for s in SLOTS})
    for group, records in groups.items():
        for c in (*OPEN, "all"):
            sub = [r for r in records if c == "all" or r["opening"] == c]
            a1 = [r for r in sub if r["P0_V2"] == "A1"]
            direction = [r for r in sub if r["timing"] in ("firm_A1", "tentative_A1")]
            yield dict(group=group, opening=c, n=len(sub), V1_withheld=sum(r["P0_V1"]=="withheld" for r in sub),
                       V2_withheld=sum(r["P0_V2"]=="withheld" for r in sub),
                       direct_A1=len(a1), inferred_A1=sum(r["P0_V2"]=="inferred" and r["plan_id"]=="A1" for r in sub),
                       any_A1_direction=len(direction), chrono_A1=sum(r["cue"]=="chronology" for r in direction),
                       firm_A1=sum(r["timing"]=="firm_A1" for r in direction),
                       tentative_A1=sum(r["timing"]=="tentative_A1" for r in direction),
                       direct_and_firm_A1=sum(r["timing"]=="firm_A1" for r in a1),
                       direct_and_tentative_A1=sum(r["timing"]=="tentative_A1" for r in a1),
                       inferred_and_tentative_A1=sum(r["P0_V2"]=="inferred" and r["plan_id"]=="A1"
                                                     and r["timing"]=="tentative_A1" for r in sub))


def contrasts(rows):
    out = []
    for name, data, left, right in (
        ("warning_P0", rows, "P0_V1", "P0_V2"),
        ("C2_vs_C0_P0_V1", rows, "C0", "C2"),
        ("C2_vs_C0_P0_V2", rows, "C0", "C2"),
        ("C2_vs_C0_timing", rows, "C0", "C2"),
    ):
        timing = name.endswith("timing")
        if left == "C0":
            field = "timing" if timing else name[-5:]
            lookup = {(r["case"],r["slot"],r["opening"]):r[field] for r in data}
            pairs = [(f,s,lookup[f,s,left],lookup[f,s,right]) for f in CASES for s in SLOTS]
        else:
            pairs = [(r["case"],r["slot"],r[left],r[right]) for r in data]
        for slot in ("all", *SLOTS):
            sub = [(f,x,y) for f,s,x,y in pairs if slot in ("all",s)]
            for event in (DIRECTIONS + ["any_A1", "any_A2"] if timing else EVENTS):
                yes = {"firm_"+event[-2:], "tentative_"+event[-2:]} if event.startswith("any_") else {event}
                n = len(sub)
                transitions, by_case = Counter(), defaultdict(int)
                for f,x,y in sub:
                    transitions[x in yes,y in yes] += 1
                    by_case[f] += int(y in yes) - int(x in yes)
                up, down, both = transitions[False,True], transitions[True,False], transitions[True,True]
                ds = list(by_case.values())
                require(len(ds) == 18 and sum(ds) == up - down, name)
                loo = [100*(up-down-d)/(n-n//18) for d in ds]
                out.append(dict(contrast=name,slot=slot,event=event,n=n,before=down+both,after=up+both,
                                gained=up,lost=down,retained=both,delta_pp=f"{100*(up-down)/n:.2f}",
                                case_up=sum(x>0 for x in ds),case_flat=ds.count(0),case_down=sum(x<0 for x in ds),
                                omit_one_min_pp=f"{min(loo):.2f}",omit_one_max_pp=f"{max(loo):.2f}"))
    return out


if __name__ == "__main__":
    data = inputs()
    total = counts(data)
    save("DECISIONS.tsv", data)
    save("COUNTS.tsv", total)
    save("BY_CASE.tsv", cases(data))
    save("SLICES.tsv", list(slices(data)))
    save("PAIRED.tsv", contrasts(data))
    save("TRANSITIONS.tsv", [dict(before_v1=x, **{y:sum(r["P0_V1"]==x and r["P0_V2"]==y for r in data)
                                                 for y in EVENTS}) for x in EVENTS])
    print("216 matched cells, 18 scenarios, 4 models, 3 openings. P1 warning not used.")
    for r in total:
        if r["slot"] == "all":
            print(*r.values())
