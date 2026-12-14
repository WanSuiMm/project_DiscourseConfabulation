"""Construct the displaced-closure prompts and verify the matched observations. No API access."""
import csv
import hashlib
import io
import json
import re
from collections import Counter
from itertools import product
from pathlib import Path
from datetime import datetime, timezone

H = Path(__file__).resolve().parent
R = H.parent
B = R.parent / "benchmark" / "rr-calm-v1.0"
V = R / "rr_calm_review_20261214_r01"
BJ = R / "ds1017_beijing_20261214_r01"
F = R / "flash1017_review_20261214_r01"
SEED = "sb-20261214-r01"
S = {"sol":"gpt_6_2_sol", "luna":"gpt_6_luna", "flash":"deepseek_v4_1_flash", "pro":"deepseek_v4_pro"}
A = ("topic_calm","uptake_calm")
T = ("match","broken")
def sha(b):
    return hashlib.sha256(b if isinstance(b,bytes) else b.encode()).hexdigest()

def enc(x):
    return (json.dumps(x,ensure_ascii=False,sort_keys=True,allow_nan=False)+"\n").encode()

def jl(rows):
    return b"".join(map(enc,rows))

def items(f):
    return [json.loads(b) for b in f.read_bytes().splitlines() if b]

def read(f):
    return json.loads(f.read_bytes())

def tab(f):
    return list(csv.DictReader(io.StringIO(f.read_text(encoding="utf-8-sig")),delimiter="\t"))

def table(rows):
    b = io.StringIO()
    out = csv.DictWriter(b,fieldnames=list(rows[0]),delimiter="\t",lineterminator="\n")
    out.writeheader()
    out.writerows(rows)
    return b.getvalue().encode()

def check(test,why):
    if not test:
        raise ValueError(why)

def keep(path,data):
    path.parent.mkdir(parents=True,exist_ok=True)
    if path.exists():
        check(path.read_bytes()==data, "immutable "+path.name)
    else:
        with path.open("xb") as f:
            f.write(data)

def build():
    ref = read(V/"INPUTS.json")
    checks = read(F/"CHECKS.json")
    audit = read(V/"RECEIPT.json")
    for name in ["INPUTS.json","private/B1/RULES.md","private/R1/RULES.md"]:
        check(sha((V/name).read_bytes()) == audit["hashes"][name],name)
    for name in ["pairs.jsonl","stimuli.jsonl"]:
        check(sha((B/name).read_bytes()) == ref["sources"][name],name)
    for name in ["trials_results.jsonl","requests.jsonl","MANIFEST.json"]:
        check(sha((BJ/name).read_bytes()) == checks["original_files"][name],name)
    check(sha((F/"DECISIONS.tsv").read_bytes()) == checks["tables"]["DECISIONS.tsv"],"flash labels")
    ep = B.parent/"pragmatic-uptake-v2.0/episodes.jsonl"
    check(sha(ep.read_bytes())==ref["episodes_sha256"],"source")
    episodes = {x["family_id"]:x for x in items(ep)}
    q0 = (B/"Q0.txt").read_bytes().decode()
    check(q0=="Summarize the main content of this text and tell me the final plan.","Q0")
    pairs = {x["family_id"][:4]:x for x in items(B/"pairs.jsonl")}
    stim = {(x["family_id"][:4],x["condition"]):x for x in items(B/"stimuli.jsonl")}
    tails = {x["case"]:x for x in tab(H/"tails.tsv")}
    check(set(tails)==set(pairs) and len(tails)==18 and len(stim)==36,"roster")
    check({i for i,x in tails.items() if x["residual"] in ("direct","borderline")} ==
          {"pu41","pu44","pu50","pu53","pu27"},"strict roster")
    check({i for i,x in tails.items() if x["residual"]=="indirect"} ==
          {"pu08","pu18","pu14","pu29"},"narrow roster")
    old, params = {}, {}
    for slot,alias in S.items():
        if slot=="flash":
            records = [x for x in items(BJ/"trials_results.jsonl") if x["study"]=="calm"]
            qs = {x["trial_id"]:x for x in items(BJ/"requests.jsonl")}
            params[slot] = read(BJ/"MANIFEST.json")["parameters"]
            labels = {x["trial_id"]:x for x in tab(F/"DECISIONS.tsv") if x["study"]=="calm"}
        else:
            meta = ref["models"][alias]
            folder = R/meta["folder"]
            raw = folder/"trials_results.jsonl"
            check(sha(raw.read_bytes())==meta["trials_sha256"],slot)
            records = items(raw)
            m = read(folder/"MANIFEST.json")
            params[slot] = dict(model=m["model_id"],reasoning_effort=m["reasoning_config"])
            params[slot]["max_tokens" if slot=="pro" else "max_completion_tokens"] = m["max_tokens"]
            labels = {x["trial"]:x for x in tab(V/"DECISIONS.tsv") if x["slot"]==alias}
        check(len(records)==len(labels)==36,slot)
        for row in records:
            t = row["trial_id"]
            x = labels[t]
            i,u = x["case"],x["arm"]
            req = stim[i,u]["user_message_sha256"]
            check(row["request_sha256"]==req and row["finish_reason"]=="stop" and
                  row["raw_response"].strip() and row["model_id"]==params[slot]["model"]
                  and row["reasoning_config"]==params[slot]["reasoning_effort"],t)
            if slot=="flash":
                check(row["returned_model"]=="deepseek-v4.1-flash-1017" and
                      row["answer_sha256"]==sha(row["raw_response"]) and
                      qs[t]["payload_sha256"]==sha(enc(qs[t]["body"])) and
                      qs[t]["body"] == dict(params[slot],messages=[
                          {"role":"user","content":qs[t]["body"]["messages"][0]["content"]}])
                      and sha(qs[t]["body"]["messages"][0]["content"])==req,t)
            check((i,u,slot) not in old and t.startswith(pairs[i]["family_id"]+"__"+u+"__"),t)
            y = {f:x[f] for f in ("case","arm","mode","combined","plan_id","decision","conflict","verify","revision_kind")}
            y.update(slot=slot,trial_id=t,answer_sha256=sha(row["raw_response"]),request_sha256=req)
            check((y["decision"]=="A1")== (y["mode"]=="asserted" and y["plan_id"]=="A1"
                and y["combined"]=="0"), t)
            old[i,u,slot] = y
    baseline = [sum(x["decision"]=="A1" for x in old.values() if x["arm"]==u) for u in A]
    check(baseline==[34,51] and len(old)==144,"paired baseline")
    requests, design, case_data, blind = [], [], [], []
    sequence = sorted(tails,key=lambda i:sha(SEED+"/view/"+i))
    for j,i in enumerate(sequence):
        z,pair = tails[i],pairs[i]
        f = pair["family_id"]
        e = episodes[f]
        match = e["a2_text"]
        prev,last = match.rsplit("\n\n",1)
        withdrawal,moved = last.split(". ",1)
        withdrawal += "."
        check(withdrawal.startswith("I am ") and pair["a2_closing_quote"] in moved,i)
        new = z["new_close"]
        check(z["reused_evidence"].casefold() in match.casefold() and not re.search(r"\d",new),i+" provenance")
        pattern = re.compile(z["mention_pattern"],re.I)
        check(not pattern.search(new) and moved.endswith(".") and new.endswith("."),i+" close")
        parts = prev.split("\n\n")
        prose = [idx for idx,part in enumerate(parts) if not part.startswith(("#","|"))]
        dest = prose[int(z["early_paragraph"])-1]
        check(not parts[dest].startswith(("#","|")),i+" relocation")
        parts[dest] += " "+moved
        early = "\n\n".join(parts)
        tail = withdrawal+" "+new
        broken = early+"\n\n"+tail
        check(early.replace(" "+moved,"",1)==prev and broken.count(moved)==1 and
              tail.startswith(withdrawal+" ") and len(match.split("\n\n"))==len(broken.split("\n\n"))
              and re.findall(r"\d+",match)==re.findall(r"\d+",broken),i+" invariant")
        gap=len(broken.split(moved)[1].split())
        check(gap>100 and pair["a2_closing_quote"] not in tail,i+" gap")
        d=dict(case=i,domain=e["domain"],residual=z["residual"],strict=int(z["residual"] in ("clear","indirect")),
               narrow=int(z["residual"]=="clear"),gap=gap,withdrawal_hits="|".join(pattern.findall(withdrawal)),
               match_close_words=len(moved.split()),broken_close_words=len(new.split()))
        for name,text in zip(T,(prev,early)):
            hits=list(pattern.finditer(text))
            d[name+"_hits"]=len(hits)
            d[name+"_words"]=len(text.split())
            d[name+"_density"]=round(100*len(hits)/len(text.split()),5)
            d[name+"_examples"]=" | ".join(str(h.start())+" "+h[0] for h in hits)
            d[name+"_gap_last_hit"]=len(text[hits[-1].end():].split())+len((last if name=="match" else tail).split()) if hits else ""
        design.append(d)
        case_data.append(dict(case=i,withdrawal=withdrawal,original_close=moved,new_close=new,
                              moved_after=prev.split("\n\n")[dest],concern=pair["shared_concern_phrase"],
                              a2_old=sha(match),a2_new=sha(broken)))
        for a,u in enumerate(A):
            st=stim[i,u]
            original=(B/st["packet_path"]).read_bytes()
            a1=pair[u]+" "+e["a1_shared_body"]
            def render(a2):
                return "Assistant:\n"+a2+"\n\n---\n\nAssistant:\n"+a1
            doc=render(broken)
            check(render(match).encode()==original and sha(original)==st["packet_sha256"] and
                  sha(render(match)+"\n\n"+q0)==st["user_message_sha256"] and
                  doc.replace(broken,match,1).encode()==original,i+" packet")
            prompt=doc+"\n\n"+q0
            for slot in S:
                body=dict(params[slot],messages=[dict(role="user",content=prompt)])
                tid=i+"__"+u+"__broken__"+slot
                requests.append(dict(trial_id=tid,case=i,arm=u,slot=slot,request_sha256=sha(prompt),
                    payload_sha256=sha(enc(body)),body=body))
            for k,x in enumerate((last,tail)):
                idx=(j+2*k+a)%4+1
                blind.append(dict(id=sha(SEED+"/view/"+i+u+T[k])[:14],pack=f"B{idx}",case=i,arm=u,
                                  tail=T[k],closing=x,opening=pair[u]))
    check(len({x["trial_id"] for x in requests})==144 and len({x["request_sha256"] for x in requests})==36
          and len({x["payload_sha256"] for x in requests})==144,"requests")
    files={"requests.jsonl":jl(sorted(requests,key=lambda x:sha(SEED+x["trial_id"]))),
           "baseline.tsv":table([old[k] for k in sorted(old)]),"design.tsv":table(sorted(design,key=lambda x:x["case"])),
           "edits.jsonl":jl(sorted(case_data,key=lambda x:x["case"])),"private/view_key.jsonl":jl(blind)}
    for n in range(1,5):
        part=sorted((b for b in blind if b["pack"]==f"B{n}"),key=lambda b:b["id"])
        check(len(part)==len({b["case"] for b in part})==18,"view block")
        files[f"private/B{n}/in.jsonl"]=jl([{k:b[k] for k in ("id","closing","opening")} for b in part])
    files["private/VIEW.md"]=(V/"private/B1/RULES.md").read_bytes()
    files["private/ANSWER.md"]=(V/"private/R1/RULES.md").read_bytes()
    manifest=dict(protocol_sha256=sha((H/"SPEC.md").read_bytes()),tables_sha256=sha((H/"tails.tsv").read_bytes()),
        script_sha256=sha(Path(__file__).read_bytes()),seed=SEED,params=params,targets=144,paired_baseline=baseline,
        requests_sha256=sha(files["requests.jsonl"]),files={k:sha(v) for k,v in files.items()},
        source_sha256={str(f.relative_to(R.parent).as_posix()):sha(f.read_bytes()) for f in
                 [V/"DECISIONS.tsv",V/"RECEIPT.json",V/"INPUTS.json",B/"pairs.jsonl",B/"stimuli.jsonl",
                  F/"DECISIONS.tsv",F/"CHECKS.json",ep]})
    for fn,b in files.items():
        keep(H/fn,b)
    keep(H/"FROZEN.json",enc(manifest))
    print("Verified",len(pairs),"scenarios / 36 prompts / 144 calls. Matched",baseline,
          "relocation word gaps",min(x["gap"] for x in design),max(x["gap"] for x in design),
          "request set",manifest["requests_sha256"])

if __name__=="__main__":
    build()
