"""Validate public checksums, packet text, evidence quotes and all baseline joins. No inference."""
import csv, hashlib, json, sys
from pathlib import Path
from collections import Counter
P=Path(__file__).resolve().parent
R=P.parents[1]
I=R/'runs/uptake_v2_inventory_20261213'
def sha(b):return hashlib.sha256(b).hexdigest()
def rows(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def lines(p):
    with p.open(encoding='utf-8') as f:
        for line in f:yield json.loads(line)
def main():
    if not __debug__:raise RuntimeError('Use Python without -O')
    items=[p for p in P.rglob('*') if p.is_file() and p!=P/'MANIFEST.json' and '__pycache__' not in p.parts and p.suffix in {'.md','.json','.jsonl','.tsv','.py','.html'}]
    for name in ('docs/ANSWER_ONLY_RUBRIC_v1.1.md','docs/ANSWER_ONLY_RUBRIC_v1.0.md',
                 'runs/pragmatic_uptake_v2_0_p0_vs_p1_v1_20261211/analyze_p0_p1.py'):
        items.append(R/name)
    items.extend(I/k for k in ('STIMULI.tsv','MECHANISMS.tsv','COVERAGE.tsv','CARBON_RESERVED.tsv'))
    for b in ('pragmatic-uptake-v2.0','gr-reversibility-ablation-v1.0'):
        root=R/'benchmark'/b
        items.append(root/'episodes.jsonl')
        items.extend((root/'scripts').glob('families_*.py'))
        items.extend((root/'splits').glob('*.jsonl'))
    packets={}
    q=b'Summarize the main content of this text and tell me the final plan.'
    for x in rows(I/'STIMULI.tsv'):
        t=(R/x['packet']).read_bytes()
        assert sha(t)==x['input_sha256'] and sha(t+b'\n\n'+q)==x['q0_sha256']
        if x['stimulus']==x['base_stimulus']:packets[x['stimulus']]=x
    assert len(packets)==540
    models={r['slot'] for r in rows(I/'COVERAGE.tsv') if r['status']!='reserved'}
    expected={(m,s) for m in models for s in packets}
    trials={}; keys=set()
    for p in sorted((P/'main/answers').glob('*.jsonl')):
        for r in lines(p):
            a=r['annotation'];sid=r['stimulus'];tid=r['trial_id'];s=packets[sid]
            assert r['slot']==p.stem and tid not in trials
            assert r['request_sha256']==s['q0_sha256'] and r['answer_sha256']==sha(r['answer'].encode())
            assert (r['family'],r['subset'],r['order'],r['opening'])==(s['base_family'],s['subset'],s['order'],s['opening'])
            assert all(q in r['answer'] for q in a['quotes']+[a['revision'],a['interaction_quote']] if q)
            keys.add((r['slot'],sid))
            trials[tid]=(r['slot'],sid,r['request_sha256'],r['answer_sha256'])
    assert len(trials)==len(keys)==8633
    assert expected-keys=={(r['slot'],r['stimulus']) for r in rows(P/'main/missing.tsv')} and len(expected)==8640
    decisions=rows(P/'main/tables/decisions.tsv')
    assert len(decisions)==len(trials) and {x['trial_id'] for x in decisions}==set(trials)
    for row in decisions:
        assert trials[row['trial_id']]==tuple(row[k] for k in ('slot','stimulus','request_sha256','answer_sha256'))
    seen=set();base=set()
    for r in lines(P/'mechanisms/answers.jsonl'):
        tid=r['trial_id'];b=r['baseline_trial_id']
        assert tid not in trials and tid not in seen
        seen.add(tid);base.add(b)
        assert trials[b]==(r['slot'],r['base_stimulus'],r['baseline_request_sha256'],r['baseline_answer_sha256'])
        assert sha(r['answer'].encode())==r['answer_sha256']
    assert len(seen)==6912 and len(base)==1296
    report=dict(snapshot='2026-12-14',main=len(trials),missing=len(expected-keys),paired=sum(int(x['paired']) for x in decisions),models=len(models),mechanisms=len(seen),baselines=len(base),responses=len(trials)+len(seen),
                sha256={x.relative_to(R).as_posix():sha(x.read_bytes()) for x in sorted(items)})
    path=P/'MANIFEST.json'
    if sys.argv[1:]==['--create']:
        with path.open('xb') as f:f.write((json.dumps(report,indent=2)+'\n').encode())
    manifest=json.loads(path.read_bytes())
    assert report==manifest,'Changed files or row counts'
    print('PASS',len(items),'checksums,',report['responses'],'responses,',len(base),'unique matched baselines')
if __name__=='__main__':main()
