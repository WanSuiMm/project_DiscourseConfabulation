"""Local extraction of the pre-existing C2 new_reason readings. No re-rating."""
from crosswalk import *
if __name__=="__main__":
    source=ROOT/"runs/opening_construct_v02_20261214_r01/summary/OPENINGS.jsonl"
    ratings=read(source)
    assert len(ratings)==270
    flags=[dict(case=q["family"][:4],subset=q["group"],C2_new_reason=q["C"]["new_reason"],
                C2_uptake=q["B"]["uptake"]) for q in ratings if q["condition"]=="C2"]
    assert len({v["case"] for v in flags})==len(flags)==90
    save(HERE/"C2_flags.tsv",encode(sorted(flags,key=lambda v:v["case"])))
    print(sha(source),Counter((q["subset"],q["C2_new_reason"]) for q in flags))
