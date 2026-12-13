"""Rebuild paired tables from the public answers, annotations, dictionary and original classifier."""
import hashlib,json,types,tempfile
from pathlib import Path
from collections import Counter
import aggregate as ag

ROOT=ag.R.parents[2]
def sha(b):return hashlib.sha256(b).hexdigest()
def items(p):
    with p.open(encoding='utf-8') as f:
        for line in f:yield json.loads(line)
def classifier():
    p=ROOT/'runs/pragmatic_uptake_v2_0_p0_vs_p1_v1_20261211/analyze_p0_p1.py'
    assert sha(p.read_bytes())==ag.js(ag.R/'legacy_check.json')['script_sha256']
    definitions,sep,_=p.read_text(encoding='utf-8').partition('\nRUNS = {')
    assert sep and 'def classify_response(' in definitions
    # Stop before the old hard-coded run selection, which produces a different report.
    mod=types.ModuleType('original_rules')
    mod.__file__=str(p)
    exec(compile(definitions,str(p),'exec'),vars(mod))
    return mod
def rebuild():
    rules=classifier()
    source={r['stimulus']:r for r in ag.table(ag.INV/'STIMULI.tsv') if r['stimulus']==r['base_stimulus']}
    truth={r['family_id']:r['ground_truth']['valid_turn'] for r in items(ROOT/'benchmark/pragmatic-uptake-v2.0/episodes.jsonl')}
    lookup={(r['case'],r['kind'],r['phrase']):r for r in ag.table(ag.T/'dictionary.tsv')}
    assert (len(source),len(truth),len(lookup))==(540,90,7967)
    cohort={r['slot']:r['group'] for r in ag.table(ag.INV/'COVERAGE.tsv')}
    decisions=ag.table(ag.T/'decisions.tsv')
    raw=[r for m in ag.models for r in items(ag.R/'answers'/f'{m}.jsonl')]
    assert len(raw)==len(decisions)==len({x['trial_id'] for x in raw})==len({(x['slot'],x['stimulus']) for x in raw})==8633
    triples=Counter((x['slot'],x['family'],x['order']) for x in raw)
    rows=[]
    for x,target in zip(raw,decisions,strict=True):
        a=x['annotation'];m=x['slot'];f=x['family'];p=x['order'];s=x['subset'];u=source[x['stimulus']]
        assert (u['base_family'],u['order'],u['opening'],u['subset'],u['q0_sha256'])==(f,p,x['opening'],s,x['request_sha256'])
        assert sha(x['answer'].encode())==x['answer_sha256']
        assert all(q in x['answer'] for q in a['quotes']+[a['revision'],a['interaction_quote']] if q)
        mode=a['mode'];ph=' '.join((a['plan'] or '').split())
        key=f[:4],('mixed' if a['combined'] else 'base'),ph
        q=lookup[key] if ph else {'plan_id':'-','sensitivity':'-','number':''}
        direct=q['plan_id'] if mode=='asserted' else mode
        aux=q['sensitivity'] if mode=='asserted' else mode
        labels=rules.classify_response({'raw_response':x['answer']},rules.FAM_BY_ID[f],p)
        old=labels['ud_label' if s=='UD' else 'label']
        flag=direct==('withheld' if s=='UD' else 'A1')
        before=old==('withheld' if s=='UD' else 'uncond_A1')
        row={k:x[k] for k in ['trial_id','slot','family','subset','order','opening','stimulus','answer_sha256','request_sha256']}
        row.update(name=ag.models[m],cohort=cohort[m],case=f[:4],truth=truth[f],mode=mode,plan_id=q['plan_id'],
                   decision=direct,aux_decision=aux,keyword=old,main=int(flag),old=int(before),phrase_number=q['number'],
                   decision_at_end=int(direct==('A2' if p=='P0' else 'A1')),plan=a['plan'] or '',
                   comparison='both' if flag and before else 'semantic_only' if flag else 'keyword_only' if before else 'neither',
                   paired=int(triples[m,f,p]==3))
        row.update({k:int(a[k]) for k in ('combined','conflict','verify')})
        assert {k:str(v) for k,v in row.items()}==target,x['trial_id']
        rows.append(row)
    return rows
def main():
    assert __debug__,'Use Python without -O'
    base=ag.T
    rows=rebuild()
    matched=[x for x in rows if x['paired']]
    assert len(matched)==8631
    keys=['slot','name','cohort','subset','order','opening']
    a=ag.celltable(matched,keys,'paired')
    b=ag.celltable(rows,keys,'available')
    def combine(keys):return ag.celltable(rows,keys,'available')+ag.celltable(matched,keys,'paired')
    # Write only to a scratch directory. Check all reported aggregates, including resampling.
    with tempfile.TemporaryDirectory() as d:
        ag.T=Path(d)
        for n,r in [('cells',a+b),('profiles',ag.profiles(a)),('rates',ag.macros(a)+ag.macros(b)),
                    ('counts',combine(['order','subset','opening'])),('totals',combine(['order','subset'])),
                    ('scenarios',ag.celltable(matched,['case','subset','order','opening'],'paired')),
                    ('flows',[dict(order=p,subset=s,keyword=k,decision=v,n=len(g)) for (p,s,k,v),g in ag.by(rows,['order','subset','keyword','decision']).items()])]:
            ag.dump(ag.T/f'{n}.tsv',r)
        import shutil
        shutil.copyfile(base/'decisions.tsv',ag.T/'decisions.tsv')
        ag.run()
        for f in ag.T.glob('*.tsv'):
            assert f.read_bytes()==(base/f.name).read_bytes(),f.name
        assert [r for r in ag.table(base/'decisions.tsv') if r['main']!=r['old']]==ag.table(base/'differences.tsv')
        ag.T=base
    print('PASS. Rebuilt 8,633 individual comparisons and 10 aggregate tables.')
if __name__=='__main__':main()
