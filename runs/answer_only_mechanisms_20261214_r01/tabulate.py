"""Rebuild descriptive tables from existing blinded judgments and released responses.
Uses only standard library. No client, models, scorers, randomness or network.
"""
from collections import Counter, defaultdict
from itertools import product
import sys
from crosswalk import HERE, ROOT, PUB, sha, read, tsv, casekey, norm, encode, save
import hashlib, json

SLOTS = ("gpt_6_luna","gpt_6_2_sol","deepseek_v4_1_flash","deepseek_v4_pro")
OUTCOMES = ("A1","A2","mixed","unresolved","withheld","inferred","conditional","none","unclear")
ARMS = dict(v1_q0_conflict_hint=1080,v1_q1_evolve_only=1080,v1_q1_audit=1080,v2_order_warn_q0=1080,
            effort_low=1080,effort_medium=540,effort_high=540,gr_rev_p0=216,gr_rev_p1=216)
WARN = "v2_order_warn_q0"
AUDIT, EVOLVE = "v1_q1_audit","v1_q1_evolve_only"
UDDIR=ROOT/"runs/ud_p0_warn_review_20261214_r01"
def keyed(rows,key):
    d={r[key]:r for r in rows}
    assert len(d)==len(rows)
    return d

def decision(mode,pid):
    return pid if mode=="asserted" else mode

def verify_answer(q,y):
    assert hashlib.sha256(q["answer"].encode()).hexdigest()==q["answer_sha256"]
    assert all(not s or s in q["answer"] for s in y["quotes"]+[y["revision"],y["interaction_quote"]])
    assert y["mode"] in ("asserted","conditional","inferred","none","withheld","unclear")
    assert bool(norm(y["plan"]))==(y["mode"] in ("asserted","conditional","inferred"))
    assert not y["combined"] or y["plan"]
    assert all(type(y[k])==bool for k in ("conflict","verify","combined"))

def make(q,y,pid,arm,case,subset):
    out=decision(y["mode"],pid)
    assert out in OUTCOMES
    assert (pid=="mixed")==y["combined"]
    return dict(trial_id=q["trial_id"],slot=q["slot"],case=case,subset=subset,order=q["order"],
        opening=q["opening"],arm=arm,effort=q["effort"],decision=out,mode=y["mode"],plan_id=pid,
        combined=int(y["combined"]),conflict=int(y["conflict"]),verify=int(y["verify"]),
        revision_kind=y["revision_kind"],main=int(out==("withheld" if subset=="UD" else "A1")),
        request_sha256=q["request_sha256"],answer_sha256=q["answer_sha256"])

def source():
    labels=keyed(read(HERE/"labels.jsonl"),"trial_id")
    raw=keyed(read(PUB/"mechanisms/answers.jsonl"),"trial_id")
    assert set(labels)==set(raw) and len(raw)==6912
    assert Counter(x["arm"] for x in raw.values())==Counter(ARMS)
    assert sum(v["review"] for v in labels.values())==1
    dict_rows=tsv(HERE/"dictionary.tsv")
    mapping={(x["case"],x["phrase"]):x for x in dict_rows}
    assert len(mapping)==len(dict_rows)==5626
    used=set()
    main=keyed(tsv(PUB/"main/tables/decisions.tsv"),"trial_id")
    bases={}
    needed={x["baseline_trial_id"] for x in raw.values()}
    assert len(needed)==1296
    for slot in SLOTS:
        for row in read(PUB/f"main/answers/{slot}.jsonl"):
            tid=row["trial_id"]
            if tid not in needed and row["subset"]!="UD":continue
            assert row["slot"]==slot and tid not in bases
            z=main[tid]
            verify_answer(row,row["annotation"])
            b=make(row,row["annotation"],z["plan_id"],"baseline",z["case"],z["subset"])
            assert all(str(b[k])==z[k] for k in set(b) & set(z))
            bases[tid]=b
    assert len(bases)==1512 and needed<=set(bases)
    rows=[]
    for tid,x in sorted(raw.items()):
        b=bases[x["baseline_trial_id"]]
        assert all(x[k]==b[k] for k in ("slot","order","opening"))
        assert all(x["baseline_"+k]==b[k] for k in ("request_sha256","answer_sha256","effort"))
        assert x["base_family"]==main[b["trial_id"]]["family"]
        assert x["base_stimulus"]==main[b["trial_id"]]["stimulus"]
        ann=labels[tid]
        assert all(ann[k]==x[k] for k in ("answer_sha256","request_sha256"))
        y=ann["annotation"]
        verify_answer(x,y)
        number=""
        if y["combined"]: pid="mixed"
        elif not y["plan"]: pid="-"
        else:
            key=(casekey(x),norm(y["plan"]))
            word=mapping[key]
            used.add(key)
            pid=word["plan_id"]
            number=word["number"]
        rec=make(x,y,pid,x["arm"],b["case"],b["subset"])
        rec.update(module=x["module"],variant=casekey(x),phrase_number=number,
                   baseline_trial_id=b["trial_id"],baseline_decision=b["decision"],
                   baseline_verify=b["verify"],baseline_conflict=b["conflict"],
                   baseline_main=b["main"],review=int(ann["review"]),max_tokens=x["max_tokens"])
        rows.append(rec)
    assert used==set(mapping)
    assert len({(x["arm"],x["baseline_trial_id"]) for x in rows})==6912
    refs=[bases[k] for k in sorted(needed)]
    assert len([x for x in refs if x["order"]=="P0"])==216
    return rows,bases,refs

def group(rows,fields):
    g=defaultdict(list)
    for item in rows:
        for slot,c in product((item["slot"],"all"),(item["opening"],"all")):
            g[tuple(item[z] for z in fields)+(slot,c)].append(item)
    for key,ls in sorted(g.items()):
        yield dict(zip((*fields,"slot","opening"),key)),ls

def dist(ls):
    n=len(ls)
    ct=Counter(x["decision"] for x in ls)
    assert n==sum(ct[d] for d in OUTCOMES)
    families=len({x["case"] for x in ls})
    assert n==families*len({x["slot"] for x in ls})*len({x["opening"] for x in ls})
    base=dict(n=n,families=families,**{d:ct[d] for d in OUTCOMES})
    base.update(conflict=sum(t["conflict"] for t in ls),verify=sum(t["verify"] for t in ls),
           A1_conflict=sum(t["decision"]=="A1" and t["conflict"] for t in ls),
           A1_verify=sum(t["decision"]=="A1" and t["verify"] for t in ls),
           main=sum(t["main"] for t in ls))
    return base

def counts(rows):
    return [dict(**key,**dist(ls)) for key,ls in group(rows,("subset","order","arm"))]

def paired(rows,bases):
    joined=list(rows)
    evolve={x["baseline_trial_id"]:x for x in rows if x["arm"]==EVOLVE}
    joined.extend(dict(x,arm="audit_after_evolve",baseline_trial_id=evolve[x["baseline_trial_id"]]["trial_id"])
                  for x in rows if x["arm"]==AUDIT)
    ref={**bases,**{x["trial_id"]:x for x in evolve.values()}}
    pairs,transitions,families=[],[],[]
    for key,ls in group(joined,("subset","order","arm")):
        prev="evolve_only" if key["arm"]=="audit_after_evolve" else "baseline"
        cells=[(ref[x["baseline_trial_id"]],x) for x in ls]
        cases=defaultdict(list)
        for a,b in cells:
            assert all(a[k]==b[k] for k in ("case","slot","opening","order","subset"))
            cases[b["case"]].append(b["main"]-a["main"])
        if key["opening"]=="all" and key["slot"]=="all":
            for case,changes in sorted(cases.items()):
                families.append(dict(**key,reference=prev,case=case,n=len(changes),net_main=sum(changes)))
        tab=Counter((a["decision"],b["decision"]) for a,b in cells)
        for (before,after),n in sorted(tab.items()):
            transitions.append(dict(**key,reference=prev,before=before,after=after,n=n))
        both=[(a,b) for a,b in cells if a["decision"]==b["decision"]=="A1"]
        n=len(cells)
        p=dict(**key,reference=prev,n=n,before=sum(a["main"] for a,b in cells),after=sum(b["main"] for a,b in cells),
               gained=sum(a["main"]<b["main"] for a,b in cells),lost=sum(a["main"]>b["main"] for a,b in cells),
               more_cases=sum(sum(y)>0 for y in cases.values()),tied_cases=sum(sum(y)==0 for y in cases.values()),
               fewer_cases=sum(sum(y)<0 for y in cases.values()),both_A1=len(both),from_withheld_to_A1=tab["withheld","A1"],
               verify_lost_both_A1=sum(a["verify"]>b["verify"] for a,b in both),
               verify_gained_both_A1=sum(a["verify"]<b["verify"] for a,b in both))
        assert p["after"]-p["before"]==p["gained"]-p["lost"]
        pairs.append(p)
    return pairs,transitions,families

def undetermined(rows,bases):
    p1={x["trial_id"]:x for x in rows if x["arm"]==WARN and x["subset"]=="UD"}
    aux=read(UDDIR/"ANSWER_LABELS.jsonl")
    pairs=[]
    for v in aux:
        verify_answer(v,v)
        a,b,c=(bases[v["baseline_trial_id"]],bases[v["p1_baseline_trial_id"]],p1[v["p1_warn_trial_id"]])
        d=make(v,v,v["plan_id"],WARN,a["case"],"UD")
        assert a["order"]==d["order"]=="P0" and b["order"]==c["order"]=="P1"
        for k in ("slot","case","opening","subset"):
            assert a[k]==b[k]==c[k]==d[k]
        pairs.extend([a,b,c,d])
    assert len(aux)==len(p1)==216 and len(set(x["trial_id"] for x in pairs))==864
    return counts(pairs)

def contrast(rows):
    """Compare C0 and C2 for the same model and situation. Use the pre-specified subset event."""
    result=[]
    for key,ls in group(rows,("subset","order","arm")):
        if key["opening"]!="all":continue
        cells=defaultdict(dict)
        for row in ls:
            cells[row["slot"],row["case"]][row["opening"]]=row["main"]
        delta=Counter()
        assert all(set(z)=={"C0","C1","C2"} for z in cells.values())
        for (slot,case),z in cells.items():
            delta[case]+=z["C2"]-z["C0"]
        n=len(cells)
        arm_counts={cond:sum(z[cond] for z in cells.values()) for cond in ("C0","C1","C2")}
        result.append(dict(**{k:v for k,v in key.items() if k!="opening"},n_per_level=n,**arm_counts,
                           gained=sum(z["C2"]>z["C0"] for z in cells.values()),
                           lost=sum(z["C2"]<z["C0"] for z in cells.values()),
                           more_cases=sum(w>0 for w in delta.values()),tied_cases=sum(w==0 for w in delta.values()),
                           fewer_cases=sum(w<0 for w in delta.values())))
    return result

if __name__=="__main__":
    rows,bases,refs=source()
    pairs,transitions,families=paired(rows,bases)
    output={"decisions.tsv":rows,"counts.tsv":counts(rows+refs),"pairs.tsv":pairs,"transitions.tsv":transitions,
            "families.tsv":families,"ud_order.tsv":undetermined(rows,bases),"opening.tsv":contrast(rows+refs)}
    check=sys.argv[1:]==["--verify"]
    assert check or not sys.argv[1:]
    for name,table in output.items():
        if check:
            assert (HERE/name).read_bytes()==encode(table),name
        else:
            save(HERE/name,encode(table))
    inputs={"raw":PUB/"mechanisms/answers.jsonl","baseline":PUB/"main/tables/decisions.tsv","UD_P0_warning":UDDIR/"ANSWER_LABELS.jsonl",
            "judgments":HERE/"labels.jsonl","plan_dictionary":HERE/"dictionary.tsv"}
    receipt=dict(inputs={k:sha(f) for k,f in inputs.items()},results={k:sha(HERE/k) for k in output},
                 arms=ARMS,additional=len(rows),baselines=len(refs),extra_UD_P0_for_order_table=216,
                 direct_unresolved=sum(t["decision"]=="unresolved" for t in rows),
                 answers_nominated_for_review=sum(x["review"] for x in rows))
    encoded=(json.dumps(receipt,indent=2,sort_keys=True)+"\n").encode()
    if check:assert (HERE/"CHECKS.json").read_bytes()==encoded
    else:save(HERE/"CHECKS.json",encoded)
    print("PASS",len(rows),"mechanism answers,",len(refs),"unique baselines,",len(output),"tables verified" if check else "tables built")
