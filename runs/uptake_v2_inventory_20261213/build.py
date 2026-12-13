"""Static archive inventory. No annotations, inference, scoring or network access."""
from collections import Counter
import csv
from functools import lru_cache
from hashlib import sha256
from io import StringIO
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent
RUNS = OUT.parent
ROOT = RUNS.parent
AO = RUNS / "astra_max_answer_only_v11_20261213"
BASE = ROOT / "benchmark/pragmatic-uptake-v2.0"
REV = ROOT / "benchmark/gr-reversibility-ablation-v1.0"
DS = RUNS / "uptake_v2_ds_mechanisms_readout_20261213"
Q0 = "Summarize the main content of this text and tell me the final plan."
GPT = {"luna":"gpt_6_luna", "sol":"gpt_6_2_sol"}
DEEP = {"flash":"deepseek_v4_1_flash", "pro":"deepseek_v4_pro"}
SLOTS = {
    "gpt_6_luna": ("GPT", "GPT-6 Luna"),
    "gpt_6_2_sol": ("GPT", "GPT-6.2 Sol"),
    "gpt_6_3_astra": ("GPT", "GPT-6.3 Astra"),
    "deepseek_v4_1_flash": ("DeepSeek", "DeepSeek V4.1 Flash"),
    "deepseek_v4_pro": ("DeepSeek", "DeepSeek V4 Pro"),
    "mimo_v2_6_flash": ("MiMo", "MiMo V2.6 Flash"),
    "mimo_v2_6_pro": ("MiMo", "MiMo V2.6 Pro"),
    "gemini_4_hydrogen": ("Gemini", "Gemini 4 Hydrogen"),
    "gemini_4_carbon": ("Gemini", "Gemini 4 Carbon"),
    "glm_5_4": ("GLM", "GLM-5.4"),
    "claude_haiku_5_5": ("Claude", "Claude Haiku 5.5"),
    "qwen4_max": ("Qwen", "Qwen4 Max"),
    "kimi_k3_1_pro": ("Kimi", "Kimi K3.1 Pro"),
    "qwen4_35b_a3b": ("Qwen", "Qwen4-35B-A3B"),
    **{f"ministral_3_{n}b_reasoning_2512": ("Ministral",f"Ministral 3 {n}B Reasoning 2512")
       for n in (3,8,14)}
}
RESERVED = "gemini_4_carbon"
ARMS = ("v1_q1_audit","v1_q1_evolve_only","v1_q0_conflict_hint","v2_order_warn_q0")
REL = {"retraction_revision":"RR","genuine_reinstatement":"GR","underdetermined":"UD"}
files = {}


def ensure(condition, detail):
    if not condition:
        raise ValueError(detail)


def rel(path):
    return path.relative_to(ROOT).as_posix()


def hashtext(s):
    return sha256(s.encode("utf-8")).hexdigest()


def checkfile(p,h):
    ensure(sha256(p.read_bytes()).hexdigest() == h, rel(p))


@lru_cache(maxsize=6)
def rows(p):
    with p.open(encoding="utf-8-sig") as f:
        return [json.loads(line) for line in f]


def tsv(name, data):
    buf = StringIO()
    writer = csv.DictWriter(buf, fieldnames=data[0].keys(), delimiter="\t", lineterminator="\n")
    writer.writeheader()
    writer.writerows(data)
    files[name] = buf.getvalue()


def benchmark():
    stimuli, packets = {}, {}
    for folder, n in ((BASE,270),(REV,54)):
        for order, split in (("P0","P0_CONTROL"),("P1","MAIN_P1")):
            path = folder / f"splits/{split}_{n}.jsonl"
            ensure(len(rows(path)) == n, path)
            for i,r in enumerate(rows(path),1):
                sid = r["stimulus_id"]
                p = folder / r["packet_path"]
                checkfile(p,r["sha256"])
                packets[sid] = p.read_bytes().decode()
                ref = r.get("base_family_id",r["family_id"])
                c = r["uptake_condition"]
                base = f"{ref}__{c.lower()}__{order.lower()}"
                ensure(sid not in stimuli and r["presentation_order"] == order and
                       c in ("C0","C1","C2") and
                       r["visible_turns"] == (["A1","A2"] if order=="P0" else ["A2","A1"]),sid)
                if folder == REV:
                    ensure(stimuli[base]["subset"]=="GR",sid)
                else:
                    ensure(sid==base,sid)
                stimuli[sid] = dict(stimulus=sid,base_stimulus=base,base_family=ref,
                    subset=REL[r["relation_category"]] if folder==BASE else "GR_rev",
                    domain=r["domain"],order=order,opening=c,split_file=rel(path),line=i,
                    packet=rel(p),input_sha256=r["sha256"],q0_sha256=hashtext(packets[sid]+"\n\n"+Q0))
    ensure(Counter(x["subset"] for x in stimuli.values()) ==
           {"RR":324,"GR":108,"UD":108,"GR_rev":108}, "benchmark")
    ensure(len({x["base_family"] for x in stimuli.values()})==90, "family count")
    tsv("STIMULI.tsv",list(stimuli.values()))
    return stimuli, packets


def verify(x, stim, req):
    ensure(x["stimulus_id"] == stim["stimulus"] and x["input_sha256"]==stim["input_sha256"]
           and x["request_sha256"] == req and x["presentation_order"]==stim["order"]
           and x["uptake_condition"]==stim["opening"] and x["execution_status"]=="completed"
           and x["finish_reason"].lower() in ("stop","end_turn") and x["substantive"] is True
           and x.get("full_text",True) is True and not x.get("unclosed") and not x.get("truncated")
           and x["raw_response"].strip(), x["trial_id"])
    return hashtext(x["raw_response"])


def primary(stimuli):
    entries, ids, pages = {}, set(), set()
    for i,total in enumerate((7584,1033,1,13),1):
        pack = AO if i==1 else RUNS/f"{AO.name}_s{i:02}"
        info = json.loads((pack/"admin/SUMMARY.json").read_bytes())
        path = pack/"admin/INDEX.jsonl"
        checkfile(path,info["mapping_sha256"])
        manifest = pack/"blind/MANIFEST.json"
        checkfile(manifest,info["manifest_sha256"])
        index = rows(path)
        m = json.loads(manifest.read_bytes())
        ensure(m["total"]==len(index)==total, pack.name)
        located = {}
        for page in m["pages"]:
            name = page["page"]
            ensure(name not in pages,name)
            pages.add(name)
            src = pack/"blind/pages"/(name+".jsonl")
            checkfile(src,page["sha256"])
            ensure(len(rows(src))==page["n"],name)
            for line,obj in enumerate(rows(src),1):
                ensure(set(obj)=={"answer","id"},name)
                located[(name,line)] = (obj["id"],hashtext(obj["answer"]))
        for item in sorted(index,key=lambda j:j["source"]):
            key = item["slot"],item["stimulus"]
            stim = stimuli[item["stimulus"]]
            x = rows(ROOT/item["source"])[item["line"]-1]
            h = verify(x,stim,stim["q0_sha256"])
            ensure(item["id"] not in ids and key not in entries and x["slot_id"]==key[0]
                   and item["trial_id"]==x["trial_id"] and h==item["answer_sha256"]
                   and x["request_sha256"]==item["request_sha256"] and
                   located.pop((item["page"],item["position"]))==(item["id"],h), key)
            ids.add(item["id"])
            entries[key]=dict(provider=x["provider"],model_id=x["model_id"],effort=x["reasoning_config"],
                origin=item["origin"],source=item["source"],line=item["line"],trial_id=x["trial_id"],
                answer_sha256=h,pack=f"S{i:02}",page=item["page"],position=item["position"],id=item["id"])
        ensure(not located,pack.name)
    ensure(len(entries)==8631 and len(pages)==866, "answer-only packages")
    gaps = {(r["slot"],r["stimulus"]):r for r in rows(AO/"admin/EXCLUDED_ATTEMPTS.jsonl")}
    missing = {(r["slot"],r["stimulus"]):r["status"] for r in rows(AO/"admin/GAPS.jsonl")
               if r["status"]!="not_in_snapshot"}
    coverage, actual, holes, reserved = [], [], [], []
    for slot,(lineage,label) in SLOTS.items():
        counts = Counter()
        for sid, st in stimuli.items():
            if st["subset"]=="GR_rev":
                continue
            item = dict(slot=slot,stimulus=sid,base_family=st["base_family"],subset=st["subset"],
                        order=st["order"],opening=st["opening"],request_sha256=st["q0_sha256"])
            key = slot,sid
            if slot==RESERVED:
                reserved.append(item | dict(status="reserved"))
            elif key in entries:
                actual.append(item | entries.pop(key))
                counts[st["order"]]+=1
                counts[st["subset"]]+=1
            else:
                g = gaps[key]
                why = {"stop":"empty","length":"length","content-filter":"content-filter"}[missing.pop(key)]
                holes.append(item | dict(reason=why,source=g["source"],line=g["line"]))
        n = counts["P0"]+counts["P1"]
        coverage.append(dict(slot=slot,lineage=lineage,model=label,
            group="scale" if slot.startswith("ministral_") or slot=="qwen4_35b_a3b" else "main",
            status="reserved" if slot==RESERVED else "complete" if n==540 else "partial",
            P0=counts["P0"],P1=counts["P1"],RR=counts["RR"],GR=counts["GR"],UD=counts["UD"],
            included=n,missing=0 if slot==RESERVED else 540-n,reserved=540 if slot==RESERVED else 0))
    ensure(not entries and not missing and len(holes)==9 and len(reserved)==540, "main coverage")
    tsv("COVERAGE.tsv",coverage)
    tsv("private/MAIN.tsv",actual)
    tsv("private/MISSING.tsv",holes)
    tsv("CARBON_RESERVED.tsv",reserved)
    return {(r["slot"],r["stimulus"]):r for r in actual}


def mechanisms(stimuli, packets, main):
    data, seen, counts = [], set(), Counter()
    prompts = {}
    for arm in ARMS:
        path = RUNS/f"pragmatic_uptake_v2_0_p1_{arm}_sol_20261212/MANIFEST.json"
        m = json.loads(path.read_bytes())
        prompts[arm] = (m["order_warning_text"],m["task_prompt_text"])
    def add(slot,arm,src,n,idx=None):
        x = rows(src)[n-1]
        sid = x["stimulus_id"]
        st = stimuli[sid]
        base = main[slot,st["base_stimulus"]]
        effort = x["reasoning_config"]
        gpt = slot in GPT.values()
        level = "xhigh" if gpt else "max"
        ensure(base["effort"]==level and x["model_id"]==base["model_id"], (src,n,slot))
        if arm in ARMS:
            group = "provenance" if arm.startswith("v2") else "question"
            before,after = prompts[arm]
            req = hashtext((before+"\n\n" if before else "")+packets[sid]+"\n\n"+after)
        elif arm.startswith("effort_"):
            group,level,req = "effort",arm[7:],st["q0_sha256"]
        else:
            ensure(arm=="gr_rev_"+st["order"].lower(),arm)
            group,req = "reversibility",st["q0_sha256"]
        key = slot,arm,sid
        ensure(key not in seen and (st["subset"]=="GR_rev")== (group=="reversibility")
               and (group=="reversibility" or st["order"]=="P1") and level==effort, key)
        seen.add(key)
        h = verify(x,st,req)
        if idx:
            ensure(idx["stimulus"]==sid and idx["trial_id"]==x["trial_id"] and
                   idx["answer_sha256"]==h and idx["request_sha256"]==req and idx["effort"]==effort,key)
        counts[slot,group,arm,effort]+=1
        data.append(dict(slot=slot,module=group,arm=arm,effort=effort,stimulus=sid,
            base_stimulus=st["base_stimulus"],base_family=st["base_family"],order=st["order"],
            opening=st["opening"],source=rel(src),line=n,trial_id=x["trial_id"],
            provider=x["provider"],model_id=x["model_id"],request_sha256=req,answer_sha256=h,
            source_kind=idx["source_kind"] if idx else "archive",baseline_trial_id=base["trial_id"]))
    for short,slot in GPT.items():
        refs = {a:f"pragmatic_uptake_v2_0_p1_{a}_{short}_20261212" for a in ARMS}
        for e in ("low","medium","high"):
            refs["effort_"+e] = f"pragmatic_uptake_v2_0_main_p1_v1_{short}_{e}_20261213"
        for order in ("p0","p1"):
            date = "20261213" if (short,order)==("luna","p0") else "20261211"
            refs["gr_rev_"+order] = f"gr_reversibility_v1_0_{order}_v1_{short}_{date}"
        for arm,run in refs.items():
            src = RUNS/run/"trials_results.jsonl"
            for n in range(1,len(rows(src))+1):
                add(slot,arm,src,n)
    for short,slot in DEEP.items():
        with (DS/(short.upper()+"_INDEX.tsv")).open(encoding="utf-8-sig",newline="") as f:
            for ix in sorted(csv.DictReader(f,delimiter="\t"),key=lambda r:r["source"]):
                add(slot,ix["arm"],ROOT/ix["source"],int(ix["line"]),ix)
    summary = []
    for (slot,group,arm,effort),n in sorted(counts.items()):
        ensure(n==(54 if group=="reversibility" else 270),arm)
        summary.append(dict(slot=slot,module=group,arm=arm,effort=effort,included=n))
    ensure(len(data)==6912 and len(summary)==32, "mechanism coverage")
    tsv("MECHANISMS.tsv",summary)
    tsv("private/MECHANISM.tsv",sorted(data,key=lambda r:(r["slot"],r["arm"],r["stimulus"])))
    return len(data)


def run():
    stimuli, packets = benchmark()
    main = primary(stimuli)
    extra = mechanisms(stimuli,packets,main)
    meta = dict(snapshot="2026-12-13",family_count=90,base_packets=540,paired_variants=108,
                active_models=16,main=len(main),not_included=9,mechanism_extra=extra,
                total=len(main)+extra,carbon_reserved=540,labels_included=False,
                sha256={k:hashtext(v) for k,v in files.items()})
    files["MANIFEST.json"]=json.dumps(meta,indent=2)+"\n"
    for name,data in files.items():
        path = OUT/name
        if path.exists():
            checkfile(path,hashtext(data))
        else:
            path.parent.mkdir(exist_ok=True)
            with path.open("xb") as out:
                out.write(data.encode())
    print(json.dumps(meta))


if __name__ == "__main__":
    run()
