"""Publication only. Requires private source archives. For a clean checkout use reproduce.py."""
import csv, hashlib, io, json
from pathlib import Path
from collections import defaultdict
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
RUN=ROOT/'runs'
A=RUN/'answer_only_main_20261214_r01'
I=RUN/'uptake_v2_inventory_20261213'
def read(p):return json.loads(p.read_bytes())
def sha(b):return hashlib.sha256(b).hexdigest()
def jl(p):return [json.loads(x) for x in p.read_bytes().splitlines() if x]
def table(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def put(p,b):
    p.parent.mkdir(parents=True,exist_ok=True)
    if type(b)==str:b=b.encode()
    if p.exists():
        assert b==p.read_bytes(),str(p)
    else:p.write_bytes(b)
def dump(p,rows):
    f=io.StringIO(newline='')
    w=csv.DictWriter(f,fieldnames=rows[0],delimiter='\t',lineterminator='\n')
    w.writeheader();w.writerows(rows)
    put(p,f.getvalue().encode('utf-8-sig'))
def main():
    for name,h in read(A/'VALIDATION.json')['sha256'].items():
        assert sha((A/name).read_bytes())==h,name
    for name,h in read(I/'MANIFEST.json')['sha256'].items():
        assert sha((I/name).read_bytes())==h,name
    meta={x['id']:x for x in table(I/'private/MAIN.tsv')}
    db={}; refs={}; archive=defaultdict(list)
    for i in range(1,6):
        p=RUN/('astra_max_answer_only_v11_20261213'+(f'_s{i:02d}' if i>1 else ''))
        b=p/'blind'
        if i==5:
            meta.update({x['id']:x for x in jl(p/'admin/INDEX.jsonl')})
        rc=read(b/'RECEIPT.json')
        assert sha((b/'ANNOTATIONS.jsonl').read_bytes())==rc['annotations_sha256']
        assert sha((b/'MANIFEST.json').read_bytes())==rc['manifest_sha256']
        anns={x['id']:x for x in jl(b/'ANNOTATIONS.jsonl')}
        assert len(anns)==rc['rows']
        for item in read(b/'MANIFEST.json')['pages']:
            pg=b/'pages'/(item['page']+'.jsonl')
            assert sha(pg.read_bytes())==item['sha256']
            for x in jl(pg):
                u=x['id']; a=anns.pop(u);m=meta[u]
                assert sha(x['answer'].encode())==m['answer_sha256'] and u not in db
                assert all(q in x['answer'] for q in [*a['quotes'],a['revision'],a['interaction_quote']] if q)
                db[u]=(x['answer'],{k:a[k] for k in ('plan','mode','combined','conflict','verify','revision','quotes','revision_kind','interaction_quote')})
        assert not anns
    available=set()
    def public(r):
        m=meta[r['id']]
        assert all(m[k]==r[k] for k in ('slot','stimulus','request_sha256','answer_sha256'))
        return dict(trial_id=m['trial_id'],**{k:v for k,v in r.items() if k not in {'id','pack','page','source','line','provenance_flag'}})
    for r in table(A/'tables/decisions.tsv'):
        u=r['id'];m=meta[u];answer,a=db.pop(u)
        assert r['mode']==a['mode'] and r['plan']==(a['plan'] or '')
        assert (r['slot'],r['stimulus']) not in available
        available.add((r['slot'],r['stimulus']))
        slot=r['slot']
        assert slot.replace('_','').isalnum()
        rec={key:m[key] for key in ('trial_id','slot','model_id','provider','effort','stimulus','request_sha256','answer_sha256')}
        rec.update({k:r[k] for k in ('family','subset','order','opening')})
        rec.update(answer=answer,annotation=a)
        refs[u]=(slot,len(archive[slot])+1)
        archive[slot].append(json.dumps(rec,ensure_ascii=False,separators=(',',':'))+'\n')
    assert not db and len(available)==len(meta)==8633 and len(archive)==16
    for slot,arr in archive.items():put(HERE/'answers'/f'{slot}.jsonl',''.join(arr))
    for p in sorted((A/'tables').glob('*.tsv')):
        dest=HERE/'tables'/p.name
        if p.stem in ('decisions','differences','review'):dump(dest,[public(x) for x in table(p)])
        else:put(dest,p.read_bytes())
    holes=[{k:x[k] for k in ('slot','stimulus','base_family','subset','order','opening','reason')} for x in table(I/'private/MISSING.tsv') if (x['slot'],x['stimulus']) not in available]
    assert len(holes)==7
    dump(HERE/'missing.tsv',holes)
    put(HERE/'VIEW.html',(A/'VIEW.html').read_bytes())
    put(HERE/'legacy_check.json',(A/'legacy_check.json').read_bytes())
    text=(A/'RESULTS.md').read_text(encoding='utf8')
    text=text.replace('[交互对照](VIEW.html)','[RR 与 GR 条件转变](../RR_GR_TRANSITIONS.md) · [离线交互图，请下载后打开](VIEW.html)')
    start=text.index('可在[原答归档]')
    text=text[:start]+'以下链接直接定位公开原答。'+text[text.index('\n',start):]
    for uid,n in sorted(refs.items(),key=lambda k:k[0]):
        if uid not in text:continue
        slot,j=n
        import re
        text=re.sub(r'第 \d+ 行，'+uid,f'[查看原答](answers/{slot}.jsonl#L{j})',text)
        assert uid not in text
    put(HERE/'RESULTS.md',text)
    # Preserve the exact aggregation and resampling functions independently of local file layout.
    score=(A/'score.py').read_text(encoding='utf8')
    pair=(A/'paired.py').read_text(encoding='utf8')
    agg=score[score.index('modes='):score.index('def mixed_map(')]+score[score.index('def counts('):score.index('def main(o,extra):')]
    agg+=pair[pair.index('SEED='):pair.index("if __name__==")].replace("T=R/'tables'","T=R/'tables'").replace("print('corpus',len(db),'seed',SEED,'draws',REPS,platform.node(),os.getpid(),datetime.datetime.now().isoformat())","print('corpus',len(db),'seed',SEED,'draws',REPS)")
    header='''"""Archived aggregation and resampling functions. Run reproduce.py for the public data."""
from pathlib import Path
from collections import Counter,defaultdict
from itertools import product
import csv,json,random
R=Path(__file__).resolve().parent
INV=R.parents[2]/'runs/uptake_v2_inventory_20261213'
def js(p):return json.loads(p.read_bytes())
def table(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f,delimiter='\\t'))
'''
    put(HERE/'aggregate.py',header+agg.rstrip()+'\n')
    print('Exported',len(available),'answers,',len(holes),'missing. Full answers without private reviewer keys.')
if __name__=='__main__':main()
