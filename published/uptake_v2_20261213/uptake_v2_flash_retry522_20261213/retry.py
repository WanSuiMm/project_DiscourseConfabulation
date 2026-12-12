"""One-time dispatch for the two named HTTP 522 gaps. No evaluation."""
from pathlib import Path
import sys, json, os
from concurrent.futures import ThreadPoolExecutor, as_completed

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / 'scripts'))
import dispatch_uptake_cloud_20261213 as cloud

source = cloud.OUT/'flash'
targets = {
    'v1_q1_evolve_only': ('pu22_design_system_rebuild__c0__p1__v1_q1_evolve_only__deepseek_v4_1_flash','max'),
    'effort_low': ('pu80_ud_docs_navigation_taxonomy__c0__p1__v1_delimited__deepseek_v4_1_flash__low','low')
}
check = cloud.check
def load(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))

def main():
    check(HERE.drive.lower() == 'd:' and HERE.parent == cloud.RUNS.resolve(), 'wrong_directory')
    check(load(source/'STATUS.json')['state']=='closed_with_gaps','source_not_closed')
    orig=load(source/'launch_6040.json')['source_hashes']
    for module in (cloud,cloud.ds):
        script=Path(module.__file__)
        check(cloud.digest(script)==orig[script.name],'changed_client')
    privacy = cloud.go.ResponsePrivacyCheck()
    requests, refs=[],{}
    for arm,(tid,effort) in targets.items():
        group=source/arm
        m=load(group/'MANIFEST.json')
        check(m['requests_sha256']==cloud.digest(group/'requests.jsonl'),'changed_requests')
        check(m['settings']['max_tokens']==cloud.CAP and m['timeout_s']==cloud.TIMEOUT,'changed_limits')
        check(m['settings']['endpoint']==cloud.ds.DEEPSEEK_BASE_URL+'/chat/completions','wrong_endpoint')
        req,=[t for t in cloud.read_rows(group/'requests.jsonl') if t['trial_id']==tid]
        old,=[t for t in cloud.read_rows(group/'trials_results.jsonl') if t['trial_id']==tid]
        check(old['retry_reason']=='http_522' and not old['raw_response'] and not old['full_text'],'not_a_522_gap')
        check(req['model_id']==old['model_id']=='deepseek-flash' and req['arm']==arm,'wrong_arm')
        check(req['reasoning_config']==old['reasoning_config']==effort,'wrong_effort')
        check(req['request_sha256']==old['request_sha256']==cloud.go.sha256_text(req['prompt']),'changed_prompt')
        check(req['input_sha256']==old['input_sha256'] and not privacy.blocked(req['prompt']),'invalid_input')
        refs[tid]=dict(original_run=old['run_id'],original_error='http_522',settings=m['settings'],
                       source_sha256=cloud.digest(group/'trials_results.jsonl'),request_sha256=req['request_sha256'])
        requests.append(req)
    key=cloud.load_env_key('DEEPSEEK_API_KEY')
    check(bool(key),'missing_credential')
    check(sys.argv[1:]==['--submit'],'requires_submit')
    with cloud.exclusive_jsonl(HERE/'dispatches.jsonl') as journal:
        check(not cloud.read_rows(HERE/'dispatches.jsonl') and not cloud.read_rows(HERE/'trials_results.jsonl'),'prior_dispatch')
        cloud.immutable(HERE/'requests.jsonl',b''.join(map(cloud.json_bytes,requests)))
        meta=dict(run_id=HERE.name,started_at=cloud.now(),pid=os.getpid(),host='local client / DeepSeek official API',
                  gpu=None,command='python -B retry.py --submit',seed=None,timeout_s=cloud.TIMEOUT,
                  max_attempts=cloud.ds.HTTP_MAX_ATTEMPTS,targets=refs,client_sha256=cloud.digest(Path(__file__)))
        cloud.immutable(HERE/'MANIFEST.json',cloud.json_bytes(meta))
        results=[]
        with cloud.exclusive_jsonl(HERE/'trials_results.jsonl') as writer, ThreadPoolExecutor(2) as pool:
            futures=[]
            for req in requests:
                journal.append(dict(trial_id=req['trial_id'],request_sha256=req['request_sha256'],dispatched_at=cloud.now()))
                futures.append(pool.submit(cloud.invoke,req,key,privacy,None,HERE.name))
            for future in as_completed(futures):
                row=future.result()
                row.update(original_run=refs[row['trial_id']]['original_run'],supplement_for='http_522')
                writer.append(row)
                results.append(row)
                print(row['stimulus_id'],row['execution_status'],row['finish_reason'],row.get('retry_reason'),flush=True)
        count=sum(r['full_text'] for r in results)
        cloud.write_json(HERE/'STATUS.json',dict(state='complete' if count==2 else 'closed_with_gaps',
                         updated_at=cloud.now(),returned=len(results),full_text=count,original_full_text=1455,
                         combined_full_text=1455+count,original_total=1458))

if __name__=='__main__':
    main()
