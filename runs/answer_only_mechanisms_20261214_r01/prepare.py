"""Reconstitute plan-only reference sheets from a sealed Answer-Only queue."""
import csv, hashlib, json
from pathlib import Path
from collections import defaultdict, Counter
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PUB = ROOT / "published/uptake_v2_20261214"
QUEUE = ROOT / "runs/astra_max_answer_only_v11_20261213_m01"
IDX = QUEUE / "admin/INDEX.jsonl"
LABELS = QUEUE / "blind/ANNOTATIONS.jsonl"
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def read(path):
    return [json.loads(line) for line in path.read_bytes().splitlines() if line]
def tsv(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))
def casekey(meta):
    base = meta["base_family"][:4]
    return "rv" + base[2:] if meta["module"] == "reversibility" else base
def norm(plan):
    return " ".join((plan or "").split())
def sheets():
    assert sha(IDX) == "e7976751c29a3f737714793d8c683304ba8975009c520fdc49dd22ff472ea50e"
    assert sha(LABELS) == "8e9974b6df1202a47def2d285a81071eca546f43227da1ec8bb15ec06309d8c4"
    meta, labels = read(IDX), read(LABELS)
    assert len(meta) == len(labels) == len({v["id"] for v in meta}) == 6912
    refs = {v["case"]:v["reference"] for v in tsv(PUB/"main/tables/dictionary.tsv")}
    for ep in read(ROOT/"benchmark/gr-reversibility-ablation-v1.0/episodes.jsonl"):
        key = "rv"+ep["base_family_id"][2:4]
        refs[key] = " | ".join(f"{a} {b}" for a,b in ep["candidate_summaries"].items())
    pool = defaultdict(set)
    for x,y in zip(meta, labels):
        assert x["id"] == y["id"]
        assert (y["mode"] in {"asserted","inferred","conditional"}) == bool(norm(y["plan"]))
        if y["plan"] and not y["combined"]:
            pool[casekey(x)].add(norm(y["plan"]))
    data = {key:sorted(pool[key]) for key in sorted(pool)}
    assert len(data) == 108
    return meta, labels, refs, data
def render(ref, phrases):
    return ref + "\n" + "".join(f"{j}\t{s}\n" for j,s in enumerate(phrases,1))
if __name__ == "__main__":
    meta, labels, refs, data = sheets()
    folder = HERE/"private/phrases"
    folder.mkdir(parents=True,exist_ok=True)
    for key, phrases in data.items():
        path = folder/(key+".tsv")
        content = render(refs[key], phrases).encode("utf-8")
        if path.exists():
            assert path.read_bytes() == content
        else:
            path.write_bytes(content)
    print(len(meta), len(data), sum(map(len,data.values())), sum(len(s) for rows in data.values() for s in rows))
