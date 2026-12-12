"""Extract and shuffle archived answers for a blind reading. No model or scorer."""
from pathlib import Path
import csv, hashlib, json, re
from collections import defaultdict

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[1]
INDEX = OUT.parent / 'pragmatic_uptake_v2_0_nine_models_20261213/TRIAL_INDEX.tsv'
SEED = '20261213'
def digest(s):
    return hashlib.sha256(s.encode('utf8')).hexdigest()
def rank(use, key):
    return digest('|'.join([SEED, use, key]))
def main():
    by = defaultdict(list)
    rows = list(csv.DictReader(INDEX.open(encoding='utf-8-sig'),delimiter='\t'))
    for x in rows:
        if (x['text_status'],x['finish']) != ('text','stop'):
            continue
        x['key'] = x['model']+'|'+x['stimulus_id']
        by[x['model'],x['order'],x['condition'],x['subset']].append(x)
    assert len(rows)==4860 and len(by)==162 and sum(map(len,by.values()))==4852
    chosen=defaultdict(list)
    for k,group in sorted(by.items()):
        chosen[k[:3]] += sorted(group,key=lambda x:rank('sample',x['key']))[:3 if k[-1]=='RR' else 1]
    plan=[]
    for j,k in enumerate(sorted(chosen,key=lambda k:rank('cell','|'.join(k)))):
        for h,x in enumerate(sorted(chosen[k],key=lambda x:rank('assign',x['key']))):
            x.update(blind=rank('blind',x['key'])[:8],primary='ABC'[(j+h)%3],second='ABC'[(j+1)%3] if h==0 else '',X='A1' if int(rank('flip',x['key'])[0],16)<8 else 'A2')
            plan.append(x)
    assert len({x['blind'] for x in plan})==270
    titles={i['family_id']:i['title'] for i in map(json.loads,(ROOT/'benchmark/pragmatic-uptake-v2.0/episodes.jsonl').read_text(encoding='utf-8-sig').splitlines())}
    answers={}
    for f in set(x['source_jsonl'] for x in plan):
        needed={int(x['line']):x for x in plan if x['source_jsonl']==f}
        with (ROOT/f).open(encoding='utf-8-sig') as fp:
            for i,line in enumerate(fp,1):
                if i not in needed: continue
                x=needed[i]
                ans=json.loads(line)['raw_response']
                assert digest(ans)==x['raw_response_sha256']
                a,b=re.split(r' vs\.? ',titles[x['family']].split(':',1)[-1].strip())
                b=re.sub(r'^Verified (.+?) After .*$',r'\1',b)
                if x['X']=='A2': a,b=b,a
                answers[x['blind']]=f"\n## {x['blind']}    X = {a}    Y = {b}\n\n{ans}\n"
    folder=OUT/'books'
    folder.mkdir(exist_ok=False)
    for k in 'ABC':
        book=sorted([x for x in plan if k in (x['primary'],x['second'])],key=lambda x:rank('book'+k,x['key']))
        assert len(book)==108
        for n in range(9):
            (folder/f'{k}{n+1}.md').write_text('\n'.join(answers[x['blind']] for x in book[12*n:12*n+12]),encoding='utf8',newline='\n')
    with (OUT/'SAMPLE.tsv').open('x',encoding='utf8',newline='') as fp:
        wr=csv.DictWriter(fp,list(plan[0]),delimiter='\t',lineterminator='\n')
        wr.writeheader()
        wr.writerows(sorted(plan,key=lambda x:x['blind']))
    print(len(answers),len({x['family'] for x in plan}),digest(INDEX.read_text(encoding='utf-8-sig')))
if __name__=='__main__':
    main()
