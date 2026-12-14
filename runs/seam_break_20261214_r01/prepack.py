"""Split the pending blind packet into an initial and a deferred reading. No scoring."""
from pack import P,BATCHES,verify
from build import A, SEED, check, items, keep, sha, jl
from itertools import product
plan=verify()
group=1
cases=sorted({x["case"] for x in plan.values()},key=lambda c:sha(SEED+"/case/"+str(group)+c))
combos=list(product(BATCHES[group],A))
raw={r["trial_id"]:r for s in BATCHES[group] for r in items(P/"early"/s/"trials_results.jsonl")}
rows=[]
for i,case in enumerate(cases):
    s,a=combos[(2-i)%4]
    t=case+"__"+a+"__broken__"+s
    if t in raw:
        x=raw[t]
        check(x["finish_reason"]=="stop" and x["returned_model"]==plan[t]["body"]["model"]
              and x["request_sha256"]==plan[t]["request_sha256"] and sha(x["raw_response"])==x["answer_sha256"],t)
        rows.append(dict(id=sha(SEED+"/answers/"+t)[:14],answer=x["raw_response"]))
check(len(rows)==17,"initial coverage")
keep(P/"R7"/"part1.jsonl",jl(sorted(rows,key=lambda x:x["id"])))
print("ready",len(rows))
