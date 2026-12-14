"""Independently count paired events and delete-one-scenario sensitivity from the trial tables."""
from tabulate import *
def report():
    trials=tsv(HERE/"decisions.tsv")
    base=keyed(tsv(PUB/"main/tables/decisions.tsv"),"trial_id")
    alt=keyed([t for t in trials if t["arm"]==EVOLVE],"baseline_trial_id")
    pairs=tsv(HERE/"pairs.tsv")
    independent=defaultdict(list)
    for x in trials:
        b=base[x["baseline_trial_id"]]
        assert (x["case"],x["slot"],x["opening"],x["order"])==(b["case"],b["slot"],b["opening"],b["order"])
        for contrast in [x["arm"]]+(["audit_after_evolve"] if x["arm"]==AUDIT else []):
            a=alt[x["baseline_trial_id"]] if contrast=="audit_after_evolve" else b
            outcome="withheld" if x["subset"]=="UD" else "A1"
            e=int(x["decision"]==outcome)-int(a["decision"]==outcome)
            for slot,opening in product([x["slot"],"all"],[x["opening"],"all"]):
                independent[x["subset"],contrast,slot,opening].append((x["case"],e))
    assert len(independent)==len(pairs)
    out=[]
    for p in pairs:
        data=independent.pop((p["subset"],p["arm"],p["slot"],p["opening"]))
        families=Counter()
        size=Counter()
        for case,n in data:
            families[case]+=n
            size[case]+=1
        assert len(set(size.values()))==1 and len(families)==(54 if p["subset"]=="RR" else 18)
        assert len(data)==int(p["n"])
        diff=sum(families.values())
        assert diff==int(p["after"])-int(p["before"])
        assert sum(e>0 for k,e in data)==int(p["gained"])
        assert sum(e<0 for k,e in data)==int(p["lost"])
        assert sum(t>0 for t in families.values())==int(p["more_cases"])
        assert sum(t==0 for t in families.values())==int(p["tied_cases"])
        assert sum(t<0 for t in families.values())==int(p["fewer_cases"])
        loo=[100*(diff-change)/(len(data)-size[k]) for k,change in families.items()]
        out.append({k:p[k] for k in ["subset","arm","slot","opening","reference","n"]}|
                   dict(families=len(families),delta_pp=f"{100*diff/len(data):.3f}",
                        omit_one_min_pp=f"{min(loo):.3f}",omit_one_max_pp=f"{max(loo):.3f}"))
    assert not independent
    records=tsv(HERE/"counts.tsv")
    for s in ("RR","GR"):
        warn=[t for t in trials if t["subset"]==s and t["arm"]==WARN and t["decision"]=="A1"]
        print(s,"warned A1",len(warn),"openings",dict(Counter(t["opening"] for t in warn)),"cases",dict(Counter(t["case"] for t in warn)))
        for c in ("C0","C1","C2","all"):
            q=next(t for t in records if t["arm"]==WARN and t["slot"]=="all" and t["opening"]==c and t["subset"]==s)
            assert int(q["A1"])==sum(c=="all" or t["opening"]==c for t in warn)
    return out
if __name__=="__main__":
    path=HERE/"scenario_deltas.tsv"
    result=encode(report())
    if sys.argv[1:]==["--verify"]:assert path.read_bytes()==result
    else:
        assert not sys.argv[1:]
        save(path,result)
    print("PASS all matched contrasts, equal scenario weights and one-scenario omissions")
