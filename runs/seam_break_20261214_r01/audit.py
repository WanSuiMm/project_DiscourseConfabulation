"""Independent integrity and arithmetic audit from exported observations."""
from collections import Counter, defaultdict
from itertools import product
import json
import math
from build import H, sha, read, items, tab, check

def audit():
    obj=read(H/"CHECKS.json")
    for key,digest in obj["hashes"].items():
        check(sha((H/key).read_bytes())==digest,key)
    plan_ids={x["id"]:x["plan_id"] for x in tab(H/"PLAN_MAP.tsv")}
    labels={x["id"]:x for x in items(H/"LABELS.jsonl")}
    orig=tab(H/"baseline.tsv")
    obs=tab(H/"DECISIONS.tsv")
    check(len(labels)==len(plan_ids)==len(orig)==144,"denominator")
    check(len(obs)==len({(x["case"],x["arm"],x["slot"],x["tail"]) for x in obs})==288,"keys")
    check({x["id"] for x in obs if x["tail"]=="broken"}==set(plan_ids)==set(labels),"labels")
    check(all({k:x[k] for k in orig[0]} in orig for x in obs if x["tail"]=="match"),"original decisions")
    signs={("match","topic_calm"):-1,("match","uptake_calm"):1,
           ("broken","topic_calm"):1,("broken","uptake_calm"):-1}
    by=defaultdict(int)
    counts=Counter()
    for x in obs:
        key=x["tail"],x["arm"]
        y=x if key[0]=="match" else labels[x["id"]]
        pid=x["plan_id"] if not x["id"] else plan_ids[x["id"]]
        wrong=(y["mode"]=="asserted" and not int(y["combined"]) and pid=="A1")
        check(wrong==(x["decision"]=="A1"),x["trial_id"])
        counts[key]+=wrong
        by[x["case"]]+=signs[key]*wrong
    p=next(x for x in tab(H/"CONTRASTS.tsv") if x["p_flip"])
    check(len(by)==18 and len(obs)==int(p["n_per_cell"])*4 and
          [counts[k] for k in signs]==[int(p[k]) for k in ["match_T","match_U","broken_T","broken_U"]],"cell totals")
    check(abs(100*sum(by.values())/72-float(p["pp"]))<0.00001,"interaction")
    magnitudes=[abs(v) for v in by.values() if v]
    extreme=sum(abs(sum(t*v for t,v in zip(pat,magnitudes)))>=abs(sum(by.values()))
                for pat in product((-1,1),repeat=len(magnitudes)))
    check(abs(float(p["p_flip"])-extreme/2**len(magnitudes))<1e-8,"sign flip")
    intervals=[100*(sum(by.values())-z)/(17*4) for z in by.values()]
    print("PASS",len(obj["hashes"]),"hashes, 288 decisions, exact sign patterns",extreme,2**len(magnitudes),
          "leave-one-scenario-out pp range",round(min(intervals),3),round(max(intervals),3))

if __name__=="__main__":
    audit()
