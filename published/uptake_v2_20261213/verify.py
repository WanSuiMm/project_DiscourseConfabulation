"""Offline checks for the public answer archive. No credentials or external packages."""
import csv
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
CLOUD = HERE/'uptake_v2_cloud_20261213'
DS = HERE/'uptake_v2_ds_mechanisms_readout_20261213'

def hash_text(s):
    return sha256(s.encode('utf8')).hexdigest()

@lru_cache(maxsize=None)
def log(p):
    return list(map(json.loads, p.read_text(encoding='utf-8-sig').splitlines()))

def rows(p):
    with p.open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f,delimiter='\t'))

def check_ds(lane):
    records=rows(DS/(lane.upper()+'_INDEX.tsv'))
    assert len(records)==len({r['trial_id'] for r in records})==1458
    originals={r['trial_id']:r for p in (CLOUD/lane).glob('*/trials_results.jsonl') for r in log(p)}
    assert len(originals)==1458
    for r in records:
        q=log(ROOT/r['request_file'])[int(r['request_line'])-1]
        a=log(ROOT/r['source'])[int(r['line'])-1]
        assert q['trial_id']==r['trial_id']==a['trial_id']
        assert hash_text(q['prompt'])==r['request_sha256']==a['request_sha256']
        assert hash_text(a['raw_response'])==r['answer_sha256']==a['answer_sha256']
        assert a['full_text'] and a['finish_reason']=='stop'
        if r['source_kind']!='original':
            prior=originals[r['trial_id']]
            assert not prior['raw_response'] and not prior['full_text']
            assert prior['request_sha256']==r['request_sha256']
    assert sum(r['source_kind']!='original' for r in records)==3
    print(lane, len(records), 'requests and answers verified, including 3 retries')

def main():
    for lane in ['flash','pro']:check_ds(lane)
    for lane,n in [('kimi',64),('qwen',43)]:
        path=CLOUD/lane/'main_p1'
        prompts={q['trial_id']:hash_text(q['prompt']) for q in log(path/'requests.jsonl')}
        answers=log(path/'trials_results.jsonl')
        assert all(prompts[a['trial_id']]==a['request_sha256'] for a in answers)
        assert sum(a['full_text'] for a in answers)==n
        print(lane,n,'complete, partial collection')
    gr=rows(HERE/'gr_p1_c2_answer_review_20261213/READINGS.tsv')
    assert len(gr)==144
    for r in gr:
        answer=log(ROOT/r['source'])[int(r['line'])-1]
        assert hash_text(answer['raw_response'])==r['answer_sha256']
        assert answer['request_sha256']==r['request_sha256']
    rev=log(HERE/'gr_reversibility_v1_0_p0_v1_luna_20261213/trials_results.jsonl')
    assert len(rev)==54 and all(a['raw_response'] and a['execution_status']=='completed' for a in rev)
    retry=HERE/'pragmatic_uptake_v2_0_retry8_20261213'
    attempts=log(retry/'trials_results.jsonl')+log(retry/'pu05_client_recovery/trials_results.jsonl')
    assert len(attempts)==9 and sum(a['execution_status']=='completed' for a in attempts)==2
    print('144 GR readings verified, 54 Luna forward responses, 2 successful main-table recoveries')
    for f in HERE.rglob('*.jsonl'):
        for row in log(f):
            assert not {'reasoning_content','pid','session_id','thread_id'} & set(row)
    for line in (HERE/'SHA256SUMS').read_text(encoding='utf8').splitlines():
        h,path=line.split('  ',1)
        assert sha256((ROOT/path).read_bytes()).hexdigest()==h,path
    print('Public archive file checksums verified.')

if __name__=='__main__':main()
