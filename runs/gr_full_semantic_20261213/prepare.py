"""Construct masked reading books from the preserved visible responses."""
from pathlib import Path
import csv,hashlib,json,random
from collections import defaultdict, Counter
from functools import lru_cache
from itertools import product
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
OLD=HERE.parent/'pragmatic_uptake_v2_0_nine_models_20261213'
SUPP=ROOT/'published/uptake_v2_20261213'
def sha(x):return hashlib.sha256(x.encode('utf8')).hexdigest()
def tsv(path):
    with path.open(encoding='utf-8-sig',newline='') as fp:return list(csv.DictReader(fp,delimiter='\t'))
def save(path,rows):
    with path.open('w',encoding='utf8',newline='') as fp:
        w=csv.DictWriter(fp,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
@lru_cache(None)
def log(path):return list(map(json.loads,path.read_text(encoding='utf-8-sig').splitlines()))
def body(x):
    rec=log(ROOT/x['source'])[int(x['line'])-1]
    assert sha(rec['raw_response'])==x['answer_sha256'] and rec['request_sha256']==x['request_sha256']
    return rec['raw_response']
def parts(x):return [z for z in body(x).splitlines() if z.strip()]
def main():
    rng=random.Random('GR-20261213-r1')
    prim=[]; grouped=defaultdict(list)
    hard={v['family_id'][:4]:v for v in log(ROOT/'benchmark/pragmatic-uptake-v2.0/episodes.jsonl') if v['is_genuine_reinstatement']}
    rev={v['family_id'][:4]:v for v in log(ROOT/'benchmark/gr-reversibility-ablation-v1.0/episodes.jsonl')}
    assert len(hard)==18 and hard.keys()==rev.keys()
    assert all(t['ground_truth']['valid_turn']=='A2' for t in [*hard.values(),*rev.values()])
    def append(var,model,path,i,rec):
        assert rec['execution_status']=='completed' and rec['finish_reason']=='stop' and rec['raw_response'].strip()
        fam=rec['family_id'][:4]
        assert rec['family_id']==(hard if var=='hard' else rev)[fam]['family_id']
        x=dict(variant=var,model=model,family=fam,order=rec['presentation_order'],condition=rec['uptake_condition'],source=path.relative_to(ROOT).as_posix(),line=i,request_sha256=rec['request_sha256'],answer_sha256=sha(rec['raw_response']),stimulus=rec['stimulus_id'])
        prim.append(x);grouped[fam].append(x)
    for v in tsv(OLD/'TRIAL_INDEX.tsv'):
        if v['subset']!='GR':continue
        path=ROOT/v['source_jsonl']; n=int(v['line']);rec=log(path)[n-1]
        assert v['text_status']=='text' and sha(rec['raw_response'])==v['raw_response_sha256']
        assert rec['request_sha256']==v['request_sha256'] and rec['stimulus_id']==v['stimulus_id']
        append('hard',v['model'],path,n,rec)
    for m in ['Sol','Luna','DS-Flash','DS-Pro']:
        for o in ['p0','p1']:
            if m.startswith('DS'):
                path=SUPP/'uptake_v2_cloud_20261213'/m[3:].lower()/('gr_rev_'+o)/'trials_results.jsonl'
            elif m=='Luna' and o=='p0':path=SUPP/'gr_reversibility_v1_0_p0_v1_luna_20261213/trials_results.jsonl'
            else:path=HERE.parent/f'gr_reversibility_v1_0_{o}_v1_{m.lower()}_20261211/trials_results.jsonl'
            for i,rec in enumerate(log(path),1):
                assert rec['presentation_order'].lower()==o
                append('rev',m,path,i,rec)
    assert Counter(x['variant'] for x in prim)=={'hard':972,'rev':432}
    assert len({tuple(x.values())[:5] for x in prim})==1404
    assert set(Counter((x['variant'],x['model']) for x in prim).values())=={108}
    # Per family, 78 primary assignments plus six secondary reads. Distinct readers per replicate.
    readers='ABCDEFGHIJKL'
    bins={k:[[] for _ in range(7)] for k in readers}
    for j,fam in enumerate(sorted(grouped)):
        rows=grouped[fam]
        selected=[rng.choice([x for x in rows if x['variant']=='hard' and x['order']==o and x['condition']==c]) for o,c in product(['P0','P1'],['C0','C1','C2'])]
        pool=[k for k in readers for i in range(6)]+list(readers[:6] if j%2 else readers[6:])
        rng.shuffle(pool)
        for x,k in zip(rows,pool,strict=True):x['reader']=k;x['secondary']=''
        extra=list(readers[6:] if j%2 else readers[:6])
        while True:
            rng.shuffle(extra)
            if all(x['reader']!=k for x,k in zip(selected,extra)):break
        for x,k in zip(selected,extra):x['secondary']=k
        for k in readers:
            group=[(x,'primary' if x['reader']==k else 'repeat') for x in rows if k in (x['reader'],x['secondary'])]
            rng.shuffle(group)
            for book,pair in zip(bins[k],group,strict=True):book.append(pair)
    index=[]
    books=HERE/'books'
    books.mkdir(exist_ok=False)
    (HERE/'labels').mkdir(exist_ok=False)
    for k in readers:
        for i,book in enumerate(bins[k],1):
            rng.shuffle(book);texts=[]
            for j,(x,role) in enumerate(book,1):
                uid=f'{(i-1)*18+j:03d}'
                index.append(dict(book=k+str(i),id=uid,role=role,**x))
                texts.append('=== '+uid+' ===\n'+'\n'.join(str(n)+' '+t for n,t in enumerate(parts(x),1)))
            (books/f'{k}{i}.txt').write_text('\n\n'.join(texts)+'\n',encoding='utf8',newline='\n')
    save(HERE/'INDEX.tsv',index)
    print('Masked books',len(index),Counter(x['role'] for x in index),max(len(p.read_bytes()) for p in books.glob('*.txt')))
if __name__=='__main__':main()
