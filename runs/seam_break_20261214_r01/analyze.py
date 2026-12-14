"""Join locked blind labels to the episode-specific plan mapping, then recompute all tables."""
import json
import platform
from collections import Counter
from pathlib import Path
import numpy as np
from build import H, R, V, BJ, S, check, items, keep, table, read, sha, tab, enc
from pack import P
import labels, manipulation, contrast

def decisions(named):
    blind=P/"map_blind.tsv"
    raw=tab(blind)
    check([r["id"] for r in raw]==[x["id"] for x in named],"mapping order")
    spec=tab(H/"mapping.tsv")
    check(len(spec)==18 and {x["input_sha256"] for x in spec}=={sha(blind.read_bytes())},"mapping SHA")
    mapped=[]
    codes={"1":"A1","2":"A2","M":"mixed","-":"-","?":"unmapped"}
    bycase={x["case"]:x["codes"] for x in spec}
    for case in sorted(bycase):
        values=[x for x in named if x["case"]==case]
        check(len(values)==len(bycase[case])==8,case)
        for x,code in zip(values,bycase[case]):
            plan=codes[code]
            check((code=="M")==x["combined"] and (code=="-")== (x["plan"] is None),x["id"]+" mapping")
            mapped.append(dict(case=case,id=x["id"],plan=x["plan"],plan_id=plan))
    check(len(mapped)==len(named)==144,"map size")
    mapping={x["id"]:x["plan_id"] for x in mapped}
    keep(H/"PLAN_MAP.tsv",table(mapped))
    old=[dict(**x,tail="match",id="") for x in tab(H/"baseline.tsv")]
    new=[]
    for z in named:
        plan=mapping[z["id"]]
        x={k:z[k] for k in ("case","slot","arm","mode","revision_kind","id","trial_id","answer_sha256")}
        for k in ("combined","conflict","verify"):
            x[k]=str(int(z[k]))
        x.update(plan_id=plan,decision=plan if z["mode"]=="asserted" else z["mode"],
                 tail="broken",request_sha256=requests[z["trial_id"]]["request_sha256"])
        new.append(x)
    rows=sorted(old+new,key=lambda z:(z["case"],z["slot"],z["tail"],z["arm"]))
    keep(H/"DECISIONS.tsv",table(rows))
    return rows

def usage():
    res=[]
    ref=read(V/"INPUTS.json")
    for slot,alias in S.items():
        path=H/"cloud"/slot
        log=items(path/"attempts.jsonl")
        valid=items(path/"trials_results.jsonl")
        prev=[x for x in items(BJ/"trials_results.jsonl") if x["study"]=="calm"] if slot=="flash" else items(
            R/ref["models"][alias]["folder"]/"trials_results.jsonl")
        check(len(prev)==len(valid)==36,slot)
        model=valid[0]["model_id"]
        res.append(dict(slot=slot,model=model,reasoning=valid[0]["reasoning_config"],
           previous_echo="|".join(sorted({str(x.get("returned_model") or "not recorded") for x in prev})),
           current_echo="|".join(sorted({str(x.get("returned_model") or "not recorded") for x in valid})),
           attempts=len(log),valid=len(valid),errors=len(log)-len(valid),
           start_utc=min(x["started_at"] for x in log),end_utc=max(x["completed_at"] for x in log),
           thinking_visible=sum(x["thinking_observed"] for x in valid),**read(path/"STATUS.json")["usage"]))
    keep(H/"USAGE.tsv",table(res))
    return res

if __name__=="__main__":
    requests={x["trial_id"]:x for x in items(H/"requests.jsonl")}
    named=labels.answers()
    rows=decisions(named)
    totals=usage()
    manipulation.run()
    contrast.report(rows)
    inputs=[p for p in sorted(H.iterdir()) if p.suffix in (".py",".tsv",".jsonl") or p.name in ("SPEC.md","FROZEN.json")]
    for folder,pattern in [(P,"[RB]*/*.jsonl"),(H/"cloud","*/*.json*")]:
        inputs.extend(sorted(folder.glob(pattern)))
    summary=dict(new=len(named),views=len(items(H/"OPENING_LABELS.jsonl")),paired=len(rows),
        attempts=sum(x["attempts"] for x in totals),tokens=sum(x["total_tokens"] for x in totals),
        seed=contrast.SEED,resamples=contrast.RESAMPLES,python=platform.python_version(),numpy=np.__version__,
        hashes={p.relative_to(H).as_posix():sha(p.read_bytes()) for p in inputs})
    keep(H/"CHECKS.json",enc(summary))
    print("Counts", {k:v for k,v in summary.items() if k!="hashes"})
