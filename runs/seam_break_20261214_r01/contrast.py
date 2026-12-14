"""Offline paired analysis. Can also run from the exported, mapped DECISIONS table."""
from collections import Counter
from math import comb
from itertools import product
import numpy as np
from build import H, S, A, T, tab, table, keep, check
from manipulation import strata

SEED = 20261214
RESAMPLES=10000
CELLS=list(product(T,A))  # Match-T, Match-U, Broken-T, Broken-U

def exact(d):
    # Integer scenario numerators. Folding signs by convolution enumerates all sign vectors.
    freq=Counter({0:1})
    for k in map(int,d):
        nxt=Counter()
        for z,n in freq.items():
            nxt[z+k]+=n
            nxt[z-k]+=n
        freq=nxt
    check(sum(freq.values())==2**len(d),"sign enumeration")
    p=sum(n for z,n in freq.items() if abs(z)>=abs(sum(d)))/2**len(d)
    plus,minus=int((d>0).sum()),int((d<0).sum())
    n=plus+minus
    sign=min(1,2*sum(comb(n,t) for t in range(min(plus,minus)+1))/2**n)
    return round(p,9),round(sign,9)

def report(rows):
    groups=strata()
    key={(x["case"],x["slot"],x["tail"],x["arm"]):x for x in rows}
    check(len(key)==len(rows)==288 and set(key)==set(product(groups["all"],S,T,A)),"crossing")
    for r in rows:
        check((r["decision"]=="A1") == (r["mode"]=="asserted" and int(r["combined"])==0 and r["plan_id"]=="A1"),r["trial_id"])
    measures={"A1":lambda r:r["decision"]=="A1","A2":lambda r:r["decision"]=="A2",
              "withheld":lambda r:r["mode"]=="withheld","conflict":lambda r:int(r["conflict"])==1,
              "revision":lambda r:r["revision_kind"] in ("override","shift"),
              "A1_incl_qualified":lambda r:r["plan_id"]=="A1" and int(r["combined"])==0}
    outcomes=("A1","A2","mixed","inferred","conditional","withheld","none","unclear","unmapped")
    counts,contrasts,transitions,scenarios=[],[],[],[]
    design={r["case"]:r for r in tab(H/"design.tsv")}
    for name,ids in groups.items():
        n=len(ids)
        resample=np.random.default_rng(SEED).integers(0,n,(RESAMPLES,n))
        for slot,slots in [("pooled",tuple(S))]+[(s,(s,)) for s in S]:
            width=len(slots)
            metadata=dict(subset=name,slot=slot,n_cases=n,n_per_cell=n*width)
            for t,a in CELLS:
                vals=[key[i,s,t,a] for i in ids for s in slots]
                decisions=Counter(x["decision"] for x in vals)
                check(set(decisions)<=set(outcomes),str(decisions))
                counts.append({**metadata,"tail":t,"arm":a,**{k:decisions[k] for k in outcomes},
                             "conflict":sum(int(x["conflict"]) for x in vals),
                             "verify":sum(int(x["verify"]) for x in vals),
                             "conflict_with_A1":sum(int(x["conflict"]) for x in vals if x["decision"]=="A1"),
                             **{k:sum(x["revision_kind"]==k for x in vals) for k in ("override","shift","nonasserted")}})
            for m,indicator in measures.items():
                grid=np.array([[sum(int(indicator(key[i,s,t,a])) for s in slots) for t,a in CELLS] for i in ids])
                mt,mu,bt,bu=grid.T
                D=(mu-mt)-(bu-bt)
                check(np.all(D==(mu-bu)-(mt-bt)),"D algebra")
                names=("match_T","match_U","broken_T","broken_U")
                if m=="A1" and name=="all":
                    for j,i in enumerate(ids):
                        case=design[i]
                        scenarios.append(dict(case=i,slot=slot,n_models=width,
                            **{k:case[k] for k in ("residual","strict","narrow","broken_density","gap")},
                            **dict(zip(names,grid[j])),d_num=D[j],d_pp=round(100*D[j]/width,4),
                            **{f"decision_{k}":key[i,slot,t,a]["decision"] if width==1 else "" for k,(t,a) in zip(names,CELLS)}))
                for metric,y in (("interaction",D),("match_U-T",mu-mt),("broken_U-T",bu-bt),
                               ("topic_B-M",bt-mt),("uptake_B-M",bu-mu)):
                    boot=y[resample].mean(axis=1)*100/width
                    lo,hi=np.percentile(boot,[2.5,97.5])
                    primary=(m=="A1" and name=="all" and width==4 and metric=="interaction")
                    p,ps=exact(y) if primary else ("","")
                    contrasts.append(dict(**metadata,outcome=m,contrast=metric,
                        **dict(zip(names,grid.sum(axis=0))),net=int(y.sum()),pp=round(100*y.mean()/width,5),
                        ci_low=round(lo,5),ci_high=round(hi,5),positive=int((y>0).sum()),zero=int((y==0).sum()),
                        negative=int((y<0).sum()),p_flip=p,p_sign=ps))
            for a in A:
                moves=Counter((key[i,s,"match",a]["decision"],key[i,s,"broken",a]["decision"]) for i in ids for s in slots)
                for (x,y),k in sorted(moves.items()):
                    transitions.append(dict(**metadata,arm=a,match=x,broken=y,n=k))
    for fname,records in [("CELLS",counts),("CONTRASTS",contrasts),("FLOWS",transitions),("SCENARIOS",scenarios)]:
        keep(H/(fname+".tsv"),table(records))
    for z in contrasts:
        if z["outcome"]=="A1" and z["contrast"]=="interaction" and (z["subset"]=="all" or z["slot"]=="pooled"):
            print(*(z[k] for k in ["subset","slot","match_T","match_U","broken_T","broken_U","pp","ci_low","ci_high","positive","zero","negative","p_flip","p_sign"]))

if __name__=="__main__":
    report(tab(H/"DECISIONS.tsv"))
