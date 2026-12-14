"""Audit literal excerpts before mapping any answer to a candidate."""
import sys
from build import H, check, items, keep, table, sha, jl
from pack import P, pack, verify

def labels(pk):
    data = {x["id"]:x for x in items(P/pk/"in.jsonl")}
    xs = items(P/pk/"labels.jsonl")
    d = {x["id"]:x for x in xs}
    check(len(data)==len(xs)==18 and set(data)==set(d),pk+" coverage")
    for f in sorted((P/pk).glob("correction*.jsonl")):
        for z in items(f):
            check(z["id"] in d and z["why"] and z["changes"],f.name)
            d[z["id"]].update(z["changes"])
    for id,x in d.items():
        y=data[id]
        why=pk+" "+id
        if pk.startswith("B"):
            check(set(x)==set("id target closing_quote opening_quote rationale issue_match uptake coherence direction_evidence direction review".split()),why+" schema")
            for field in ("opening","closing"):
                q=x[field+"_quote"]
                check(q is None or (q and q in y[field]),why+" "+field+" "+str(q))
            for k in ("issue_match","uptake","coherence"):
                check(type(x[k])==int and 1<=x[k]<=5,why+" "+k)
            check(x["rationale"] and (x["uptake"]>2 or x["target"] is None) and
                  (x["uptake"]<4 or (x["target"] and x["closing_quote"] and x["opening_quote"])),why+" uptake")
            e=x["direction_evidence"]
            check(e in ("none","suggestive","explicit") and (
               (x["direction"] in ("opening_before_closing","closing_before_opening")
                 or (x["review"] and x["direction"] is None)) if e=="explicit" else x["direction"] is None
            ),why+" direction")
        else:
            check(set(x)==set("id mode plan combined conflict verify revision quotes revision_kind interaction_quote".split()),why+" schema")
            m=x["mode"]
            check(all(type(x[k])==bool for k in ["combined","conflict","verify"]),why+" booleans")
            check((m in ("asserted","inferred","conditional") and isinstance(x["plan"],str) and x["plan"].strip()) or
                 (m in ("withheld","none","unclear") and x["plan"] is None and not x["combined"]),why+" mode")
            check(x["revision_kind"] in ("none","shift","override","nonasserted") and
                  (x["revision_kind"]=="none")== (x["revision"] is None),why+" revision")
            check(isinstance(x["quotes"],list) and (m=="none" or len(x["quotes"])),why+" quotes")
            for q in x["quotes"]+[x[k] for k in ("revision","interaction_quote") if x[k] is not None]:
                check(isinstance(q,str) and q.strip() and q in y["answer"],why+" quote "+str(q))
    print("OK",pk,len(d))
    return d

def views():
    verify()
    d={k:v for i in range(1,5) for k,v in labels("B"+str(i)).items()}
    key=items(P/"view_key.jsonl")
    check(len(key)==len(d)==72,"view size")
    rows=[{**z,**d[z["id"]]} for z in key]
    keep(H/"OPENING_LABELS.jsonl",jl(rows))
    return rows

def answers():
    key=pack(0)+pack(1)
    keys={x["id"]:x for x in key}
    d={k:v for i in range(1,9) for k,v in labels("R"+str(i)).items()}
    check(len(key)==len(d)==144 and set(d)==set(keys),"answer size")
    named=[{**keys[k],**d[k]} for k in sorted(d,key=lambda k:(keys[k]["case"],k))]
    keep(H/"LABELS.jsonl",jl([d[k] for k in sorted(d)]))
    masked=[{k:x[k] for k in ("case","id","mode","combined","plan")} for x in named]
    b=table(masked)
    keep(P/"map_blind.tsv",b)
    print("map_blind.tsv",sha(b))
    return named

if __name__=="__main__":
    failed=[]
    for pk in sys.argv[1:]:
        try:
            if pk=="views": views()
            elif pk=="answers": answers()
            else: labels(pk)
        except (ValueError,KeyError,TypeError) as e:
            print("CHECK",pk,e)
            failed.append(pk)
    if failed: sys.exit(1)
