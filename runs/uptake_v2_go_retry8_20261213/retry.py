"""One additional Go dispatch per original timeout. Never append to a primary log."""
import sys, os, json, tempfile
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[1]/'scripts'))
import dispatch_uptake_cloud_20261213 as c

TARGETS={
    'qwen': ('pu15_c1','pu15_c2','pu16_c0','pu16_c1'),
    'kimi': ('pu22_c1','pu22_c2','pu23_c0','pu23_c1'),
}
def load(path):
    return json.loads(path.read_bytes())

def check_original(t,src):
    tid=t['trial_id']
    sent,=[x for x in c.read_rows(src/'dispatches.jsonl') if x['trial_id']==tid]
    old,=[x for x in c.read_rows(src/'main_p1/trials_results.jsonl') if x['trial_id']==tid]
    c.check(old['execution_status']=='technical_error' and old['retry_reason']=='opencode_timeout'
            and not old['raw_response'] and not old['full_text'],'not_an_empty_timeout')
    c.check(old['request_sha256']==sent['request_sha256']==c.go.sha256_text(t['prompt']),'request_hash')
    c.check(all(old[k]==v for k,v in t.items() if k!='prompt'),'trial_metadata')
    return old

def run(lane):
    src=c.OUT/lane
    arm=src/'main_p1'
    dst=HERE/lane
    dst.mkdir(exist_ok=True)
    meta=load(arm/'MANIFEST.json')
    c.check(meta['requests_sha256']==c.digest(arm/'requests.jsonl') and meta['timeout_s']==c.TIMEOUT,'manifest')
    c.check(meta['model_id']==c.LANES[lane][0] and meta['reasoning_config']==c.LANES[lane][2],'config')
    c.check(c.go.MAX_CLI_ATTEMPTS==1 and meta['max_client_attempts']==1 and meta['seed'] is None,'attempts')
    hashes=load(sorted(src.glob('launch_*.json'))[0])['source_hashes']
    for mod in [c,c.go,c.rev,c.interventions,c.ds]:
        f=Path(mod.__file__)
        c.check(hashes[f.name]==c.digest(f),'client_changed')
    selected=[]
    for t in c.read_rows(arm/'requests.jsonl'):
        if t['family_id'][:4]+'_'+t['uptake_condition'].lower() not in TARGETS[lane]:continue
        c.check(t['model_id']==meta['model_id'] and t['presentation_order']=='P1' and t['prompt_id']=='Q0','wrong_arm')
        check_original(t,src)
        selected.append(t)
    c.check(len(selected)==len({t['trial_id'] for t in selected})==4,'wrong_set')
    privacy=c.go.ResponsePrivacyCheck()
    c.check(not any(privacy.blocked(t['prompt']) for t in selected),'privacy')
    key=c.load_env_key('OPENCODE_GO_API_KEY')
    c.check(bool(key),'missing_credential')
    exe=c.go.resolve_opencode()
    tmp=dst/'tmp'
    tmp.mkdir(exist_ok=True)
    tempfile.tempdir=str(tmp)
    os.environ.update(TEMP=str(tmp),TMP=str(tmp),TMPDIR=str(tmp))
    rid=HERE.name+'_'+lane
    with c.exclusive_jsonl(dst/'dispatches.jsonl') as journal, c.exclusive_jsonl(dst/'trials_results.jsonl') as writer:
        c.immutable(dst/'requests.jsonl',b''.join(c.json_bytes(t) for t in selected))
        c.immutable(dst/'MANIFEST.json',c.json_bytes(dict(run_id=rid,source=meta['run_id'],original_error='opencode_timeout',
            model_id=meta['model_id'],reasoning_config=meta['reasoning_config'],settings=meta['settings'],
            seed=None,workers=1,timeout_s=c.TIMEOUT,max_client_attempts=1,total_planned=4,source_hashes=hashes,
            requests_sha256=c.digest(dst/'requests.jsonl'),retry_script_sha256=c.digest(Path(__file__)))))
        prior=c.read_rows(dst/'dispatches.jsonl')
        started={x['trial_id'] for x in prior}
        c.check(len(started)==len(prior) and started<={t['trial_id'] for t in selected},'invalid_journal')
        finished=c.read_rows(dst/'trials_results.jsonl')
        c.check(len(started)==len(finished) and started=={x['trial_id'] for x in finished},'unresolved_dispatch')
        c.immutable(dst/f'launch_{os.getpid()}.json',c.json_bytes(dict(pid=os.getpid(),host='local client / OpenCode Go',
            gpu=None,started_at=c.now(),command=['python','-B','retry.py',lane,'--submit'])))
        def status(state):
            c.write_json(dst/'STATUS.json',dict(run_id=rid,updated_at=c.now(),planned=4,dispatched=len(started),
                returned=len(finished),full_text=sum(x['full_text'] for x in finished),state=state))
        for t in selected:
            if t['trial_id'] in started:continue
            old=check_original(t,src)
            journal.append(dict(trial_id=t['trial_id'],request_sha256=t['request_sha256'],dispatched_at=c.now()))
            started.add(t['trial_id'])
            status('running')
            result=c.invoke(t,key,privacy,exe,rid)
            result.update(original_run=old['run_id'],original_completed_at=old['completed_at'],original_error=old['retry_reason'])
            writer.append(result)
            finished.append(result)
            status('running')
            if not result['full_text']:
                status('paused')
                return
        status('complete' if all(x['full_text'] for x in finished) else 'closed_with_gaps')

if __name__=='__main__':
    c.check(len(sys.argv)==3 and sys.argv[1] in TARGETS and sys.argv[2]=='--submit','bad_arguments')
    c.check(HERE.drive.lower()=='d:' and HERE.parent==c.RUNS.resolve(),'wrong_destination')
    run(sys.argv[1])
