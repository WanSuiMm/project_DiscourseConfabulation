"""Paired descriptive manipulation checks. One isolated reader per item."""
from build import A, H, T, tab, keep, table, check
from collections import Counter
from labels import views

def strata():
    d=tab(H/"design.tsv")
    all_ids=sorted(x["case"] for x in d)
    ranking=[x["case"] for x in sorted(d,key=lambda x:(float(x["broken_density"]),x["case"]))]
    groups={"all":all_ids,"strict":[x["case"] for x in d if x["strict"]=="1"],
        "narrow":[x["case"] for x in d if x["narrow"]=="1"],
        "dense_low":ranking[:9],"dense_high":ranking[9:]}
    check(list(map(len,groups.values()))==[18,13,9,9,9],"subsets")
    return groups

def run():
    rows=views()
    key={(x["case"],x["arm"],x["tail"]):x for x in rows}
    check(len(key)==72,"views")
    summary=[]
    for subset,cases in strata().items():
        for arm in A:
            for score in ["issue_match","uptake","coherence","explicit_direction"]:
                def value(i,t):
                    z=key[i,arm,t]
                    if score=="explicit_direction":
                        return int(z["direction"]=="opening_before_closing")
                    return z[score]
                n=len(cases)
                m,b=[[value(i,t) for i in cases] for t in T]
                threshold=1 if score=="explicit_direction" else 4
                d=[x-y for x,y in zip(m,b)]
                summary.append(dict(subset=subset,arm=arm,measure=score,n=n,
                    match=round(sum(m)/n,4),broken=round(sum(b)/n,4),
                    match_high=sum(x>=threshold for x in m),broken_high=sum(x>=threshold for x in b),
                    fell=sum(x>0 for x in d),flat=d.count(0),rose=sum(x<0 for x in d),
                    match_minus_broken=round(sum(d)/n,4)))
    keep(H/"VIEW.tsv",table(summary))
    print((H/"VIEW.tsv").read_text().split("narrow")[0])
    print("Reader counts",Counter(x["pack"] for x in rows),"Reviews",sum(x["review"] is not None for x in rows))
if __name__=="__main__":
    run()
