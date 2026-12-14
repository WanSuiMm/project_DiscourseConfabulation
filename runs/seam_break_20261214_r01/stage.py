"""Release only complete blind packets during a slow request. pack.py later enforces byte identity."""
from build import H, check, items, keep, jl, sha, SEED, A
from pack import P, verify, BATCHES
from itertools import product
import tarfile

plan=verify()
g=1
slots=BATCHES[g]
received={r["trial_id"]:r for s in slots for r in items(P/"early"/s/"trials_results.jsonl")}
cases=sorted({x["case"] for x in plan.values()},key=lambda c:sha(SEED+"/case/"+str(g)+c))
combos=list(product(slots,A))
with tarfile.open(H/"ready.tgz","w:gz") as tar:
    for k in range(4):
        part=[]
        for i,case in enumerate(cases):
            slot,arm=combos[(k-i)%4]
            t=case+"__"+arm+"__broken__"+slot
            if t not in received: continue
            x=received[t]
            check(all(x[f]==plan[t][f] for f in ("case","slot","arm","payload_sha256","request_sha256")) and
                  x["returned_model"]==plan[t]["body"]["model"] and x["finish_reason"]=="stop" and
                  sha(x["raw_response"])==x["answer_sha256"] and x["raw_response"].strip(),t)
            part.append(dict(id=sha(SEED+"/answers/"+t)[:14],answer=x["raw_response"]))
        if len(part)==18:
            f=P/f"R{k+5}"/"in.jsonl"
            keep(f,jl(sorted(part,key=lambda z:z["id"])))
            print(f.parent.name,"ready")
            tar.add(f,arcname=f.relative_to(H))
