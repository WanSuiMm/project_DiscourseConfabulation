"""Single-use supplement for the Pro low-effort trial stopped by HTTP 522."""
import json, os, sys
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parents[1] / 'scripts'))
import dispatch_uptake_cloud_20261213 as c

def main():
    check = c.check
    check(sys.argv[1:] == ['--submit'] and here.drive.lower() == 'd:' and here.parent == c.RUNS.resolve(), 'output_or_mode')
    src = c.OUT / 'pro'
    arm = src / 'effort_low'
    tid = 'pu23_support_knowledge_video_library__c1__p1__v1_delimited__deepseek_v4_pro__low'
    old_launch = json.loads((src/'launch_38076.json').read_text(encoding='utf-8'))
    for module in [c, c.ds, c.go, c.interventions, c.rev]:
        f = Path(module.__file__)
        check(c.digest(f) == old_launch['source_hashes'][f.name], 'changed_client')
    meta = json.loads((arm/'MANIFEST.json').read_text(encoding='utf-8'))
    check(meta['requests_sha256'] == c.digest(arm/'requests.jsonl'), 'changed_requests')
    check(meta['settings']['max_tokens'] == c.CAP and meta['timeout_s'] == c.TIMEOUT, 'limits')
    check(meta['settings']['endpoint'] == c.ds.DEEPSEEK_BASE_URL+'/chat/completions', 'endpoint')
    q, = [r for r in c.read_rows(arm/'requests.jsonl') if r['trial_id']==tid]
    prior = [r for f in src.glob('*/trials_results.jsonl') for r in c.read_rows(f)]
    previous = c.read_rows(src/'dispatches.jsonl')
    check(len(previous)==len(prior)==1458 and len({r['trial_id'] for r in prior})==1458, 'prior_count')
    check({r['trial_id'] for r in previous}=={r['trial_id'] for r in prior}, 'unresolved_dispatch')
    by_id={r['trial_id']:r for r in prior}
    good={r['trial_id'] for r in prior if r['full_text']}
    for path in here.parent.glob('uptake_v2_pro_retry*/trials_results.jsonl'):
        for rec in c.read_rows(path):
            if not rec['full_text']: continue
            previous_row=by_id[rec['trial_id']]
            check(rec['request_sha256']==previous_row['request_sha256'] and not previous_row['raw_response'], 'unexpected_prior_retry')
            check(rec['answer_sha256']==c.go.sha256_text(rec['raw_response']) and rec['finish_reason']=='stop','prior_retry_integrity')
            good.add(rec['trial_id'])
    check(len(good)==1457 and set(by_id)-good=={tid}, 'wrong_or_completed_gap')
    old=by_id[tid]
    check(old['trial_id']==tid and old['retry_reason']=='http_522' and not old['raw_response'], 'not_522')
    check(q['model_id']==old['model_id']=='deepseek-v4-pro' and q['reasoning_config']==old['reasoning_config']=='low', 'config')
    check(q['request_sha256']==old['request_sha256']==c.go.sha256_text(q['prompt']), 'hash')
    check(q['input_sha256']==old['input_sha256'] and q['arm']==arm.name,'input')
    privacy = c.go.ResponsePrivacyCheck()
    check(not privacy.blocked(q['prompt']), 'privacy_check')
    check(meta['settings']['reasoning_effort']=='low' and meta['seed'] is None,'manifest_setting')
    check(json.loads((src/'STATUS.json').read_bytes())['state']=='closed_with_gaps','lane_active')
    for journal in here.parent.glob('uptake_v2_pro_retry*/dispatches.jsonl'):
        check(all(v['trial_id']!=tid for v in c.read_rows(journal)),'prior_pu23_dispatch')
    key = c.load_env_key('DEEPSEEK_API_KEY')
    check(key and c.ds.HTTP_MAX_ATTEMPTS==1, 'credentials_or_attempts')
    with c.exclusive_jsonl(here/'dispatches.jsonl') as journal, c.exclusive_jsonl(here/'trials_results.jsonl') as writer:
        check(not c.read_rows(here/'dispatches.jsonl') and not c.read_rows(here/'trials_results.jsonl'), 'already_dispatched')
        c.immutable(here/'requests.jsonl',c.json_bytes(q))
        c.immutable(here/'MANIFEST.json',c.json_bytes(dict(run_id=here.name,original_run=old['run_id'],
            trial_id=tid,original_error='http_522',request_sha256=q['request_sha256'],settings=meta['settings'],
            source_hashes=old_launch['source_hashes'],client_sha256=c.digest(Path(__file__)),max_attempts=1,seed=None,timeout_s=c.TIMEOUT,started_at=c.now(),pid=os.getpid(),
            gpu=None,host='local client / DeepSeek official API',command='python -B retry.py --submit')))
        journal.append(dict(trial_id=tid,request_sha256=q['request_sha256'],dispatched_at=c.now()))
        r=c.invoke(q,key,privacy,None,here.name)
        r.update(original_run=old['run_id'],supplement_for='http_522')
        writer.append(r)
        c.write_json(here/'STATUS.json',dict(state='complete' if r['full_text'] else 'incomplete',
            returned=1,full_text=int(r['full_text']),finish_reason=r['finish_reason'],retry_reason=r.get('retry_reason'),
            updated_at=c.now()))
        print(tid,r['execution_status'],r['finish_reason'],r.get('retry_reason'),flush=True)
        check(r['full_text'] and r['finish_reason']=='stop' and r['answer_sha256']==c.go.sha256_text(r['raw_response']) and r['raw_response'].strip(), 'retry_incomplete')

if __name__=='__main__':
    main()
