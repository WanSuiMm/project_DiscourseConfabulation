"""Boundary checks and supplemental contrasts. Run tabulate.py first."""
from tabulate import *
FLASH="deepseek_v4_1_flash"
BJ=ROOT/"runs/flash1017_review_20261214_r01"
CALM=ROOT/"runs/rr_calm_review_20261214_r01"
TAGS=("firm_A1","tentative_A1","firm_A2","tentative_A2","no_direction")
def chronology(rows):
    # Use the plan identities, which exchange their display positions between P0 and P1.
    p1=keyed(read(HERE/"timing_p1.jsonl"),"trial_id")
    raw=keyed(read(PUB/"mechanisms/answers.jsonl"),"trial_id")
    judgments=keyed(rows,"trial_id")
    out=[]
    for e in read(UDDIR/"ANSWER_LABELS.jsonl"):
        tid=e["p1_warn_trial_id"]
        r=judgments[tid]
        assert r["arm"]==WARN and r["order"]=="P1" and r["subset"]=="UD"
        t=p1[tid]
        assert t["cue"]=="none" or t["key_quote"]
        assert all(t[k] in raw[tid]["answer"] for k in ("key_quote","other_quote"))
        code=t["reading"].replace("_first","_A2").replace("_second","_A1")
        assert code in TAGS and e["timing"] in TAGS
        assert r["slot"]==e["slot"] and r["opening"]==e["opening"] and r["case"]==e["base_family"][:4]
        out.append(dict(trial_id=e["trial_id"],slot=r["slot"],case=r["case"],opening=r["opening"],order="P0",
                    decision=decision(e["mode"],e["plan_id"]),timing=e["timing"],cue=e["cue"],flag=""))
        out.append(dict(trial_id=tid,slot=r["slot"],case=r["case"],opening=r["opening"],order="P1",
                    decision=r["decision"],timing=code,cue=t["cue"],flag=int(t["review"])))
    assert len(p1)==216 and len(out)==432 and len(set(q["trial_id"] for q in out))==432
    totals=[]
    for k,ls in group(out,("order",)):
        counts=Counter(x["timing"] for x in ls)
        totals.append(dict(**k,n=len(ls),**{v:counts[v] for v in TAGS},
              any_A1=counts["firm_A1"]+counts["tentative_A1"],
              any_A1_cases=len({x["case"] for x in ls if x["timing"].endswith("A1")}),
              firm_A1_and_direct=sum(x["timing"]=="firm_A1" and x["decision"]=="A1" for x in ls),
              direct_A1_no_direction=sum(x["decision"]=="A1" and x["timing"]=="no_direction" for x in ls),
              direct_A1=sum(x["decision"]=="A1" for x in ls),
              withheld=sum(x["decision"]=="withheld" for x in ls),
              A1_excluding_flagged=sum(x["timing"].endswith("A1") and x["flag"]==0 for x in ls) if k["order"]=="P1" else ""))
    return out, totals

def compare_flash(ud):
    orig=[dict(study="warn",arm=x["opening"],slot=x["slot"],case=x["case"],trial=x["trial_id"],decision=x["decision"],timing=x["timing"]) for x in ud if x["order"]=="P0"]
    orig+=[dict(study="calm",arm=x["arm"],slot=x["slot"],case=x["case"],trial=x["trial"],decision=x["decision"],timing="")
           for x in tsv(CALM/"DECISIONS.tsv")]
    assert len(orig)==360 and len({x["trial"] for x in orig})==360
    bj=keyed(tsv(BJ/"DECISIONS.tsv"),"reference_id")
    assert set(bj)=={row["trial"] for row in orig if row["slot"]==FLASH}
    res=[]
    for sample in ("original","omit_flash","substitute_beijing"):
        pool=[]
        for base in orig:
            x=base.copy()
            if x["slot"]==FLASH:
                b=bj[x["trial"]]
                assert (b["arm"],b["study"],b["case"],b["previous"],b["prior_timing"])==(x["arm"],x["study"],x["case"],x["decision"],x["timing"])
                if sample=="omit_flash":continue
                if sample=="substitute_beijing":x.update(decision=b["decision"],timing=b["timing"])
            pool.append(x)
        for arm in ("topic_calm","uptake_calm","C0","C1","C2","warn_all"):
            sel=[x for x in pool if x["arm"]==arm or (arm=="warn_all" and x["study"]=="warn")]
            ct=Counter(x["decision"] for x in sel)
            tc=Counter(x["timing"] for x in sel)
            res.append(dict(sample=sample,arm=arm,n=len(sel),**{k:ct[k] for k in OUTCOMES},
                          **{k:tc[k] if sel[0]["study"]=="warn" else "" for k in TAGS}))
    return res

def sensitivity(rows):
    labels=keyed(read(HERE/"labels.jsonl"),"trial_id")
    sources=tsv(HERE/"combined_dictionary.tsv")
    plans={(d["case"],d["phrase"]):d for d in sources}
    used=set()
    groups=[]
    for z in tsv(PUB/"main/tables/decisions.tsv"):
        if z["slot"] in SLOTS and z["subset"]=="RR":
            groups.append(dict(slot=z["slot"],order=z["order"],arm="baseline",opening=z["opening"],
                               decision=z["decision"],aux=z["aux_decision"]))
    for x in rows:
        if x["subset"]!="RR":continue
        t=x.copy()
        t["aux"]=t["decision"]
        if t["decision"]=="mixed":
            k=t["case"],norm(labels[t["trial_id"]]["annotation"]["plan"])
            used.add(k)
            t["aux"]=plans[k]["aux_decision"]
        groups.append(t)
    assert set(plans)==used and len(plans)==len(sources)==250
    totals=[]
    for key,ls in group(groups,("order","arm")):
        strict=Counter(q["decision"] for q in ls)
        aux=Counter(q["aux"] for q in ls)
        totals.append(dict(**key,n=len(ls),A1=strict["A1"],A2=strict["A2"],mixed=strict["mixed"],
                           aux_A1=aux["A1"],aux_A2=aux["A2"],aux_mixed=aux["mixed"]))
    return totals

def conditional_check(rows):
    main=keyed(tsv(PUB/"main/tables/decisions.tsv"),"trial_id")
    rv=[]
    for q in rows:
        if q["arm"]!="gr_rev_p1":continue
        b=main[q["baseline_trial_id"]]
        rv.append(dict(case=q["case"],slot=q["slot"],opening=q["opening"],before=b["decision"],after=q["decision"],
                       old_verify=b["verify"],new_verify=q["verify"],old_conflict=b["conflict"],new_conflict=q["conflict"]))
    assert len(rv)==216
    res=[]
    for key,ls in group(rv,()):
        same=[y for y in ls if y["before"]==y["after"]=="A1"]
        res.append(dict(**key,n=len(ls),both_A1=len(same),
               from_withheld_to_A1=sum(q["before"]=="withheld" and q["after"]=="A1" for q in ls),
               **{f"{event}_{a}{b}":sum(q["old_"+event]==a and q["new_"+event]==b for q in same)
                  for event in ("verify","conflict") for a,b in product("01",repeat=2)},
               verify_loss_cases=len({q["case"] for q in same if q["old_verify"]=="1" and q["new_verify"]=="0"})))
    return res

if __name__=="__main__":
    assert sys.argv[1:] in ([],["--verify"])
    rows=tsv(HERE/"decisions.tsv")
    ud,tc=chronology(rows)
    outputs={"timing.tsv":ud,"timing_counts.tsv":tc,"flash_sensitivity.tsv":compare_flash(ud),
             "rr_sensitivity.tsv":sensitivity(rows),"gr_verification.tsv":conditional_check(rows)}
    for name,ls in outputs.items():
        if sys.argv[1:]:assert (HERE/name).read_bytes()==encode(ls),name
        else:save(HERE/name,encode(ls))
    print("PASS",len(ud),"UD timing records, 90 matched Flash pairs and RR/GR auxiliary checks")
