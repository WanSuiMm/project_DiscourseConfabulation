"""Read-only reconciliation of frozen Flash archive and successful supplements."""
import hashlib, json
from pathlib import Path

here=Path(__file__).resolve().parent
src=here.parent/'uptake_v2_cloud_20261213'/'flash'
prev=here.parent/'uptake_v2_flash_retry522_20261213'
def sha(b):
    return hashlib.sha256(b).hexdigest()
def rows(f):
    return [json.loads(t) for t in f.read_text(encoding='utf-8-sig').splitlines()]

requests={}
for path in sorted(src.glob('*/requests.jsonl')):
    cfg=json.loads((path.parent/'MANIFEST.json').read_text(encoding='utf-8-sig'))
    assert sha(path.read_bytes())==cfg['requests_sha256']
    for q in rows(path):
        assert q['trial_id'] not in requests and q['request_sha256']==sha(q['prompt'].encode())
        requests[q['trial_id']]=q
assert len(requests)==1458
first,selected={},{}
for tag,files in [('original',sorted(src.glob('*/trials_results.jsonl'))),
                  ('http_522',[prev/'trials_results.jsonl']),('length',[here/'trials_results.jsonl'])]:
    for f in files:
        for i,r in enumerate(rows(f),1):
            tid=r['trial_id']
            q=requests[tid]
            assert all(q[k]==r[k] for k in ['request_sha256','input_sha256','model_id','reasoning_config','arm','stimulus_id'])
            if tag=='original':
                assert tid not in first
                first[tid]=r
            else:
                old=first[tid]
                assert not old['full_text'] and not old['raw_response']
                assert (old['retry_reason'] if tag=='http_522' else old['finish_reason'])==tag
            if not r['full_text']:
                continue
            assert tid not in selected and r['finish_reason']=='stop' and r['raw_response'].strip()
            assert r['answer_sha256']==sha(r['raw_response'].encode())
            selected[tid]=[tid,r['arm'],r['reasoning_config'],tag,str(r.get('max_tokens',16384)),
                           f.relative_to(here.parents[1]).as_posix(),str(i),r['request_sha256'],r['answer_sha256']]
assert set(first)==set(selected)==set(requests)
header='trial_id arm reasoning_config source_kind max_tokens source_jsonl line request_sha256 answer_sha256'.split()
data=''.join('\t'.join(row)+'\n' for row in [header]+[selected[k] for k in requests]).encode()
f=here/'FLASH_INDEX.tsv'
if f.exists():
    assert f.read_bytes()==data
else:
    with f.open('xb') as out:
        out.write(data)
print(len(selected),{tag:sum(r[3]==tag for r in selected.values()) for tag in ['original','http_522','length']},sha(data))
