"""Index public answer files without calling a provider. Python 3.10+."""
import csv, hashlib, json, sys
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
INITIAL=HERE.parent/'uptake_v2_20261213/uptake_v2_cloud_20261213'
LIVE=ROOT/'runs/uptake_v2_cloud_20261213'
RETRY=ROOT/'runs/uptake_v2_go_retry8_20261213'
LANES=('qwen','kimi')
FIELDS=('run_id trial_id family_id stimulus_id relation_category is_genuine_reinstatement is_underdetermined '
        'slot_id model_id provider reasoning_config split view prompt_id presentation_order uptake_condition '
        'request_sha256 input_sha256 raw_response token_usage execution_status substantive retry_reason '
        'finish_reason retries attempts completed_at arm answer_sha256 full_text').split()
PROVENANCE=['original_run','original_completed_at','original_error']
def sha(data):return hashlib.sha256(data).hexdigest()
def rel(path):return path.relative_to(ROOT).as_posix()
def read(p):return json.loads(p.read_bytes())
def rows(p):
    data=p.read_bytes()
    assert not data or data.endswith(b'\n'),p.name
    return [json.loads(line) for line in data.splitlines()]
def save(p,data):
    with p.open('xb') as f:f.write(data)
def dump(records):
    return b''.join((json.dumps(x,ensure_ascii=False)+'\n').encode() for x in records)
def clean(x,repair=False):
    return {k:x[k] for k in FIELDS+(PROVENANCE if repair else [])}
def original(lane):return INITIAL/lane/'main_p1/trials_results.jsonl'
def export():
    # One cutoff per lane. Ignore in-flight calls, record complete lines only.
    files={}
    for lane in LANES:
        old=rows(original(lane))
        batches=[]
        for arm in ['main_p1','p0_control']:
            p=LIVE/lane/arm/'trials_results.jsonl'
            if p.exists(): batches.extend(clean(x) for x in rows(p))
        assert batches[:len(old)]==old
        prior=RETRY/lane
        restored=[clean(x,True) for x in rows(prior/'trials_results.jsonl')]
        assert read(prior/'STATUS.json')['state']=='complete' and len(restored)==4
        assert {x['trial_id'] for x in restored}=={x['trial_id'] for x in rows(prior/'dispatches.jsonl')}
        files[lane+'_continued.jsonl']=dump(batches[len(old):])
        files[lane+'_recovered.jsonl']=dump(restored)
        files[lane+'_manifest.json']=(json.dumps(read(prior/'MANIFEST.json'),indent=2)+'\n').encode()
    assert not any((HERE/name).exists() for name in files)
    for name,data in files.items():save(HERE/name,data)
    save(HERE/'cutoff_utc.txt',(datetime.now(timezone.utc).isoformat()+'\n').encode())

def index():
    result=[]
    for lane in LANES:
        prompts={}
        for arm in ('main_p1','p0_control'):
            src=INITIAL/lane/arm/'requests.jsonl'
            assert sha(src.read_bytes())==read(src.parent/'MANIFEST.json')['requests_sha256']
            for n,t in enumerate(rows(src),1):
                assert t['trial_id'] not in prompts and sha(t['prompt'].encode())==t['request_sha256']
                prompts[t['trial_id']]=(t,rel(src),n)
        assert len(prompts)==540
        old,valid={},{}
        retry_meta=read(HERE/(lane+'_manifest.json'))
        assert retry_meta['settings']==read(original(lane).parent/'MANIFEST.json')['settings']
        source_types=[('initial',original(lane)),('continued',HERE/(lane+'_continued.jsonl')),
                      ('recovered',HERE/(lane+'_recovered.jsonl'))]
        for kind,path in source_types:
            for line,x in enumerate(rows(path),1):
                tid=x['trial_id']
                q,src,n=prompts[tid]
                assert x==clean(x,kind=='recovered')
                assert all(x[k]==v for k,v in q.items() if k!='prompt')
                assert tid not in valid
                if kind=='recovered':
                    fail,failfile,failno=old[tid]
                    assert fail['retry_reason']==x['original_error']=='opencode_timeout'
                    assert not fail['raw_response'] and not fail['full_text']
                    assert x['original_completed_at']==fail['completed_at'] and x['original_run']==fail['run_id']
                    assert x['run_id']==retry_meta['run_id'] and x['full_text']
                else:
                    assert tid not in old
                    old[tid]=(x,rel(path),line)
                    failfile,failno='',''
                if not x['full_text']: continue
                assert x['execution_status']=='completed' and x['finish_reason'] in ('stop','end_turn')
                assert x['raw_response'].strip() and sha(x['raw_response'].encode())==x['answer_sha256']
                valid[tid]=dict(lane=lane,trial_id=tid,kind=kind,request=src,request_line=n,
                    source=rel(path),line=line,request_sha256=q['request_sha256'],answer_sha256=x['answer_sha256'],
                    failed_source=failfile,failed_line=failno)
        stats=Counter(x['kind'] for x in valid.values())
        assert stats['recovered']==4 and stats['initial']=={'kimi':64,'qwen':43}[lane]
        print(lane,'complete texts',len(valid),'of 540',dict(stats),'other returned gaps',len(old)-len(valid))
        result.extend(valid[k] for k in prompts if k in valid)
    return result
def main():
    build=sys.argv[1:]==['--export']
    assert build or not sys.argv[1:]
    if build: export()
    records=index()
    path=HERE/'INDEX.tsv'
    if build:
        with path.open('x',encoding='utf8',newline='') as f:
            w=csv.DictWriter(f,fieldnames=records[0].keys(),delimiter='\t',lineterminator='\n')
            w.writeheader()
            w.writerows(records)
    with path.open(encoding='utf8',newline='') as f:
        assert list(csv.DictReader(f,delimiter='\t'))==[{k:str(v) for k,v in x.items()} for x in records]
    checks=''.join(sha(f.read_bytes())+'  '+f.name+'\n' for f in sorted(HERE.iterdir())
                   if f.is_file() and f.name not in {'README.md','SHA256SUMS'})
    if build: save(HERE/'SHA256SUMS',checks.encode())
    assert (HERE/'SHA256SUMS').read_text(encoding='utf8')==checks
    print('Verified eight replacements for empty timeouts. No pre-existing answer duplicated.')
if __name__=='__main__':main()
