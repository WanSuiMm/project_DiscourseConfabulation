"""Verify the cloud receipts and remove all metadata for Answer-Only v1.1."""
import sys
from build import H, read, items, sha, keep, jl, check, SEED, A, enc

P = H/"private"
BATCHES = [("sol","luna"),("flash","pro")]

def verify():
    manifest = read(H/"FROZEN.json")
    for k,v in manifest["files"].items():
        check(sha((H/k).read_bytes())==v,k)
    for k,f in [("protocol","SPEC.md"),("tables","tails.tsv"),("script","build.py")]:
        check(sha((H/f).read_bytes())==manifest[k+"_sha256"],f)
    return {x["trial_id"]:x for x in items(H/"requests.jsonl")}

def load(slot, plan):
    path = H/"cloud"/slot
    results = items(path/"trials_results.jsonl")
    log = items(path/"attempts.jsonl")
    dispatch = items(path/"dispatches.jsonl")
    status = read(path/"STATUS.json")
    check(status["state"]=="complete" and not status["held"] and not (path/"held.jsonl").exists(),slot)
    check(len(results)==len({r["trial_id"] for r in results})==36==status["completed"],slot)
    check(len(dispatch)==len(log)==len({r["dispatch_id"] for r in log})==status["attempts"],slot)
    check({r["dispatch_id"] for r in log}=={r["dispatch_id"] for r in dispatch},slot)
    good={r["dispatch_id"]:r for r in log if r["error"] is None}
    check(len(good)==36 and set(good)=={r["dispatch_id"] for r in results},slot)
    for r in results:
        t=r["trial_id"]
        x=plan[t]
        check(x["slot"]==slot and all(x[k]==r[k] for k in
              ["case","arm","slot","trial_id","request_sha256","payload_sha256"]),t)
        check(x["payload_sha256"]==sha(enc(x["body"])) and
              sha(x["body"]["messages"][0]["content"])==r["request_sha256"],t)
        check(x["body"]["model"]==r["model_id"]==r["returned_model"] and
              x["body"]["reasoning_effort"]==r["reasoning_config"],t)
        check(r["raw_response"].strip() and sha(r["raw_response"])==r["answer_sha256"]
              and r["finish_reason"]=="stop" and r["http_status"]==200
              and (slot!="flash" or r["thinking_observed"]),t)
        check({k:v for k,v in r.items() if k not in ("raw_response","answer_sha256")}==good[r["dispatch_id"]],t)
    for k,v in status["usage"].items():
        check(v==sum(r.get("token_usage",{}).get(k,0) for r in log),slot+" tokens")
    return results

def pack(g):
    plan=verify()
    slots=BATCHES[g]
    raw={r["trial_id"]:r for slot in slots for r in load(slot,plan)}
    cases=sorted({x["case"] for x in raw.values()},key=lambda c:sha(SEED+"/case/"+str(g)+c))
    combos=[(s,a) for s in slots for a in A]
    key=[]
    for i,case in enumerate(cases):
        for j,(slot,arm) in enumerate(combos):
            t=case+"__"+arm+"__broken__"+slot
            k="R"+str(1+g*4+(i+j)%4)
            key.append(dict(id=sha(SEED+"/answers/"+t)[:14],pack=k,trial_id=t,slot=slot,
                            arm=arm,case=case,answer_sha256=raw[t]["answer_sha256"]))
    key.sort(key=lambda x:x["id"])
    check(len(raw)==len({k["id"] for k in key})==72,"unique")
    for n in range(1+g*4,5+g*4):
        pk="R"+str(n)
        part=[z for z in key if z["pack"]==pk]
        check(len(part)==len({x["case"] for x in part})==18 and
            sum(x["arm"]==A[0] for x in part)==9,pk)
        keep(P/pk/"in.jsonl",jl([dict(id=z["id"],answer=raw[z["trial_id"]]["raw_response"]) for z in part]))
    keep(P/f"answer_key_{g}.jsonl",jl(key))
    print("verified",slots,len(raw),"unique valid results, four balanced blind packets")
    return key

if __name__=="__main__":
    for group in sys.argv[1:]:
        pack(int(group))
