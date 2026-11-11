"""Send frozen requests to remote Codex inference in fresh memory-off processes."""
import argparse
import concurrent.futures
import json
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

RUN = Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser()
parser.add_argument('--trials',nargs='+',required=True)
parser.add_argument('--workers',type=int,default=3)
args=parser.parse_args()
rows={r['trial_id']:r for r in json.loads((RUN/'TRIALS.json').read_text(encoding='utf-8'))}
codex=shutil.which('codex.exe')
assert codex

def launch(trial):
    row=rows[trial]
    assert not (RUN/'events'/f'{trial}.jsonl').exists(), 'No automatic overwriting or retry.'
    work=Path(tempfile.mkdtemp(prefix=f'dc36_{trial}_'))
    command=[codex,'--no-daemon','exec','--ignore-user-config','--skip-git-repo-check',
      '-m','gpt-6-luna','-c','model_reasoning_effort="max"',
      '-c','approval_policy="never"','--sandbox','read-only',
      '-c','features.memories=false','-c','memories.use_memories=false','-c','memories.generate_memories=false',
      '-c','project_doc_max_bytes=0','-c','features.shell_tool=false','-c','features.unified_exec=false',
      '-c','features.multi_agent=false','-c','features.multi_agent_v2=false','-c','features.plugins=false',
      '-c','features.remote_plugin=false','-c','features.skill_search=false','-c','features.skip_host_skill_discovery=true',
      '-c','features.image_generation=false','-c','features.view_image=false','-c','web_search="disabled"',
      '-C',str(work),'--color','never','--json','--output-last-message',str(RUN/'raw'/f'{trial}.cli.txt'),'-']
    request=(RUN/row['request_path']).read_bytes()
    with (RUN/'events'/f'{trial}.jsonl').open('wb') as out, (RUN/'events'/f'{trial}.stderr.txt').open('wb') as err:
        proc=subprocess.Popen(command,stdin=subprocess.PIPE,stdout=out,stderr=err)
        proc.communicate(input=request)
    receipt={'trial_id':trial,'process_exit_code':proc.returncode,'requested_model':'gpt-6-luna',
             'requested_effort':'max','fresh_process':True,'remote_inference':True,'memory_feature_disabled':True,
             'memory_use_disabled':True,'memory_generation_disabled':True,'shell_tools_disabled':True,
             'ignore_user_config':True,'project_docs_disabled':True,'no_daemon':True}
    (RUN/'native_receipts'/f'{trial}.launch.json').write_text(json.dumps(receipt,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({'trial':trial,'exit_code':proc.returncode}),flush=True)
    return proc.returncode

with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
    codes=list(pool.map(launch,args.trials))
raise SystemExit(0 if all(c==0 for c in codes) else 1)
