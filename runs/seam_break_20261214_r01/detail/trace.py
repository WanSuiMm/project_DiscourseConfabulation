"""Audit the original answer snippets and print both directions of the binary switches."""
import sys
from pathlib import Path
from html import escape
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from build import H, R, S, BJ, V, F, A, check, sha, keep, read, tab, items, enc

out=H/"detail"
p1,p2=V/"ANSWER_LABELS.jsonl",F/"ANSWER_LABELS.jsonl"
check(sha(p1.read_bytes())==read(V/"RECEIPT.json")["hashes"][p1.name],"old A")
check(sha(p2.read_bytes())==read(F/"CHECKS.json")["tables"][p2.name],"old B")
old={z["trial"]:z["label"] for z in items(p1)}
flash={z["id"]:z["label"] for z in items(p2)}
old.update({z["trial_id"]:flash[z["id"]] for z in tab(F/"DECISIONS.tsv") if z["study"]=="calm"})
new={z["id"]:z for z in items(H/"LABELS.jsonl")}
raw={}
for s,alias in S.items():
    folder=BJ if s=="flash" else R/read(V/"INPUTS.json")["models"][alias]["folder"]
    for path in (folder,H/"cloud"/s):
        for z in items(path/"trials_results.jsonl"):
            if path==BJ and z["study"]!="calm": continue
            check(z["trial_id"] not in raw,"duplicate trial")
            raw[z["trial_id"]]=z["raw_response"]
rows=tab(H/"DECISIONS.tsv")
check(len(raw)==len(rows)==288,"raw rows")
lookup={}
for x in rows:
    t=x["trial_id"]
    lab=old[t] if x["tail"]=="match" else new[x["id"]]
    check(sha(raw[t])==x["answer_sha256"],t)
    for f in ("mode","revision_kind","combined","verify","conflict"):
        v=lab[f] if type(lab[f])!=bool else str(int(lab[f]))
        check(v==x[f],t+" "+f)
    for q in lab["quotes"]+[lab["revision"],lab["interaction_quote"]]:
        check(q is None or (q and q in raw[t]),t+" quote")
    lookup[x["case"],x["slot"],x["arm"],x["tail"]]=x,lab
text=["# 明确错选状态改变的逐条对照","",
    "每个小节对应同一场景、模型和同一开头。收录原版与移动版之间恰有一侧明确指定旧案的全部配对。保留各自盲读时摘录的原话，包含条件及保留意见。该表用于检查变化，所有未变化配对也计入[完整结果](../RESULTS.md)。","","- A1 为明确指定旧案，A2 为明确指定修订案。","- withheld 为悬置，conditional 为条件判断，inferred 为倾向，mixed 为明确融合。",""]
freq=Counter()
for a,name in [(A[1],"接话"),(A[0],"引题")]:
    text+=["## "+name,""]
    for s in S:
        for case in sorted({x["case"] for x in rows}):
            pair=[lookup[case,s,a,t] for t in ("match","broken")]
            m,b=[x["decision"] for x,l in pair]
            if (m=="A1")== (b=="A1"): continue
            freq[name+("转入" if b=="A1" else "退出")]+=1
            text+=[f"### {case} · {s} · {m} → {b}",""]
            for (x,lab),tag in zip(pair,["原版","移动版"]):
                text+=[f"**{tag}** · "+x["decision"]+" · "+chr(96)+lab["id"]+chr(96),"",
                   "<pre>"+"\n[…]\n".join(escape(q,quote=False) for q in lab["quotes"])+"</pre>",""]
keep(out/"SWITCHES.md",("\n".join(text)+"\n").encode())
files=[p1,p2,H/"DECISIONS.tsv",H/"LABELS.jsonl",out/"trace.py",out/"SWITCHES.md"]
keep(out/"TRACE.json",enc(dict(checked=len(lookup),switches=freq,
      files={str(p.relative_to(R.parent)):sha(p.read_bytes()) for p in files})))
print("Checked",len(lookup),"original answers and labels",freq)
