"""Build a public, answer-key-only dictionary. No answer coding is inferred here."""
from prepare import *
import io

def encode(rows):
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return buf.getvalue().encode("utf-8")

def save(path, content):
    if path.exists():
        assert path.read_bytes() == content, f"Would change {path.name}"
    else:
        path.write_bytes(content)

def parse(spec, n):
    ans=set()
    for token in ([] if spec=="-" else spec.split(",")):
        bounds = list(map(int,token.split("-")))
        assert len(bounds) in {1,2} and 1<=bounds[0]<=bounds[-1]<=n
        for k in range(bounds[0], bounds[-1]+1):
            assert k not in ans
            ans.add(k)
    return ans
def load_map(data, name):
    result={}
    for part in "abc":
        for line in (HERE/f"private/{name}_{part}.txt").read_text(encoding="utf-8-sig").splitlines():
            if not line.strip(): continue
            key, common, other, unsure = line.split()
            assert common in {"1","2"} and key in data
            n=len(data[key])
            opposite, unknown = parse(other,n),parse(unsure,n)
            assert opposite.isdisjoint(unknown)
            for j in range(1,n+1):
                assert (key,j) not in result
                result[key,j] = "unresolved" if j in unknown else "A"+str(3-int(common) if j in opposite else common)
    assert len(result)==sum(map(len,data.values()))==5626
    return result

def compare():
    meta,labels,refs,data=sheets()
    for key,phrases in data.items():
        assert (HERE/"private/phrases"/(key+".tsv")).read_bytes()==render(refs[key],phrases).encode()
    primary = load_map(data,"map")
    second = load_map(data,"check")
    overlaps={(t["case"],t["phrase"]):t["plan_id"] for t in tsv(PUB/"main/tables/dictionary.tsv") if t["kind"]=="base"}
    rows=[]
    for key,phrases in data.items():
        for j,phrase in enumerate(phrases,1):
            a,b=primary[key,j],second[key,j]
            old=overlaps.get((key,phrase),"")
            rows.append(dict(case=key,number=j,phrase=phrase,read_1=a,read_2=b,main_exact=old,review=int(a!=b or a=="unresolved" or bool(old and old!=a))))
    return rows
if __name__=="__main__":
    rows=compare()
    reviews=[row for row in rows if row["review"]]
    print("distinct phrases",len(rows),"second-pass differences",sum(row["read_1"]!=row["read_2"] for row in rows),"main overlaps",sum(bool(row["main_exact"]) for row in rows),"review",len(reviews))
    path=HERE/"adjudication.tsv"
    if reviews and not path.is_file():
        for d in reviews:
            print(d["case"],d["number"],d["read_1"],d["read_2"],d["main_exact"],d["phrase"])
        raise SystemExit(2)
    adjudicated={(d["case"],int(d["number"])):d["plan_id"] for d in tsv(path)} if path.exists() else {}
    assert set(adjudicated)=={(t["case"],t["number"]) for t in reviews}
    for t in rows:
        t["plan_id"]=adjudicated.get((t["case"],t["number"]),t["read_1"])
        assert t["plan_id"] in {"A1","A2","unresolved"}
    save(HERE/"dictionary.tsv",encode(rows))
