"""Supplement only the verified length-only pu84 gap in Flash."""
import json, os, sys
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parents[1]/'scripts'))
import dispatch_uptake_cloud_20261213 as c

src = c.OUT/'flash'
prev = here.parent/'uptake_v2_flash_retry522_20261213'
arm = src/'v2_order_warn_q0'
tid = 'pu84_ud_symposium_poster_sessions__c2__p1__v2_order_warn_q0__deepseek_v4_1_flash'
cap = 32768
check = c.check

def load(f):
    return json.loads(f.read_text(encoding='utf-8-sig'))

def main():
    check(sys.argv[1:]==['--submit'] and here.drive.lower()=='d:' and here.parent==c.RUNS.resolve(),'mode_or_path')
    hashes=load(src/'launch_6040.json')['source_hashes']
    for mod in [c, c.ds]:
        f=Path(mod.__file__)
        check(c.digest(f)==hashes[f.name],'changed_client')
    m=load(arm/'MANIFEST.json')
    check(c.digest(arm/'requests.jsonl')==m['requests_sha256'],'changed_request_file')
    q,=[t for t in c.read_rows(arm/'requests.jsonl') if t['trial_id']==tid]
    orig=[r for f in src.glob('*/trials_results.jsonl') for r in c.read_rows(f)]
    byid={r['trial_id']:r for r in orig}
    old=byid[tid]
    check(len(orig)==len(byid)==1458 and sum(r['full_text'] for r in orig)==1455,'old_counts')
    check(not old['raw_response'] and old['execution_status']=='empty_response' and old['finish_reason']=='length','not_empty')
    check(old['token_usage']['completion_tokens_details']['reasoning_tokens']==m['settings']['max_tokens']==16384,'original_cap')
    check(q['model_id']==old['model_id']=='deepseek-flash' and q['reasoning_config']==old['reasoning_config']=='max','model')
    check(q['input_sha256']==old['input_sha256'] and q['request_sha256']==old['request_sha256']==c.go.sha256_text(q['prompt']),'request_hash')
    check(m['settings']['endpoint']==c.ds.DEEPSEEK_BASE_URL+'/chat/completions' and m['timeout_s']==c.TIMEOUT,'endpoint')
    done={r['trial_id'] for r in orig if r['full_text']}
    for r in c.read_rows(prev/'trials_results.jsonl'):
        a=byid[r['trial_id']]
        check(a['retry_reason']=='http_522' and a['request_sha256']==r['request_sha256'] and r['full_text'],'supplement')
        done.add(r['trial_id'])
    check(set(byid)-done=={tid},'gap_mismatch')
    privacy=c.go.ResponsePrivacyCheck()
    check(not privacy.blocked(q['prompt']),'privacy')
    key=c.load_env_key('DEEPSEEK_API_KEY')
    check(key and c.ds.HTTP_MAX_ATTEMPTS==1,'credential_or_attempts')
    with c.exclusive_jsonl(here/'dispatches.jsonl') as sent,c.exclusive_jsonl(here/'trials_results.jsonl') as writer:
        check(not c.read_rows(here/'dispatches.jsonl') and not c.read_rows(here/'trials_results.jsonl'),'already_sent')
        c.immutable(here/'requests.jsonl',c.json_bytes(q))
        c.immutable(here/'MANIFEST.json',c.json_bytes(dict(run_id=here.name,trial_id=tid,original_run=old['run_id'],
            original_finish='length',original_max_tokens=16384,settings=dict(m['settings'],max_tokens=cap),
            request_sha256=q['request_sha256'],input_sha256=q['input_sha256'],source_hashes=hashes,
            seed=None,timeout_s=c.TIMEOUT,pid=os.getpid(),gpu=None,host='local client / DeepSeek official API',
            command='python -B retry.py --submit',started_at=c.now(),max_client_attempts=1)))
        sent.append(dict(trial_id=tid,request_sha256=q['request_sha256'],dispatched_at=c.now(),max_tokens=cap))
        c.CAP=cap
        row=c.invoke(q,key,privacy,None,here.name)
        row.update(original_run=old['run_id'],supplement_for='length',max_tokens=cap)
        writer.append(row)
        ok=bool(row['full_text'] and row['finish_reason']=='stop' and row['raw_response'].strip()
                and row['answer_sha256']==c.go.sha256_text(row['raw_response']) and row['request_sha256']==old['request_sha256'])
        c.write_json(here/'STATUS.json',dict(state='complete' if ok else 'incomplete',updated_at=c.now(),
            full_text=int(ok),returned=1,original_full_text=1455,retry522_full_text=2,combined_full_text=len(done)+int(ok),
            total=1458,finish_reason=row['finish_reason'],retry_reason=row.get('retry_reason')))
        print(tid,row['execution_status'],row['finish_reason'],row.get('retry_reason'),row['token_usage'],flush=True)
        check(ok,'incomplete')

if __name__=='__main__':
    main()
