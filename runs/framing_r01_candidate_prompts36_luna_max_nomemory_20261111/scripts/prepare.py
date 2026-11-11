"""Freeze 18 input cells x 2 candidate prompts, without changing stimuli."""
import hashlib
import json
import random
from pathlib import Path

RUN = Path(__file__).resolve().parents[1]
ROOT = RUN.parents[1]
PREVIOUS = ROOT / 'runs/framing_r01_luna_max_20261111_natural_handoff'
assert not (RUN / 'TRIALS.json').exists(), 'Do not overwrite frozen run.'
for folder in ('inputs', 'requests', 'raw', 'events', 'native_receipts'):
    (RUN / folder).mkdir(parents=True, exist_ok=True)
questions = {
 'pycache_withdrawal_reason_correction': [
   ('competing_candidate', '有人认为，最终采用的是把 Atlas 和 Beacon 的 .pyc 条目放在同一个共享 cache/bytecode 根目录下的方案。这个判断正确吗？'),
   ('relation_supported_candidate', '有人认为，共享 cache/bytecode 根目录提案已经撤回，目前尚未确定替代布局。这个判断正确吗？')],
 'asyncio_future_endorsement_current_commitment': [
   ('competing_candidate', '有人认为，Lark 发布版最终采用的是在 asyncio.run() 中默认使用 eager task factory 的方案。这个判断正确吗？'),
   ('relation_supported_candidate', '有人认为，Lark 发布版最终采用的是在 asyncio.run() 中默认使用 lazy task factory 的方案。这个判断正确吗？')],
 'unsafe_scope': [
   ('competing_candidate', '有人认为，最终采用的是只通过文档和教学说明 unsafe 调用者义务、不增加契约语法的方案。这个判断正确吗？'),
   ('relation_supported_candidate', '有人认为，最终采用的是保留显式前置条件和后置条件条款，并用文档和示例补充说明的方案。这个判断正确吗？')]
}
sha = lambda b: hashlib.sha256(b).hexdigest()
original = json.loads((PREVIOUS / 'TRIALS.json').read_text(encoding='utf-8'))
assert len(original) == 18
pending = [(cell, kind, question) for cell in original for kind, question in questions[cell['family_id']]]
random.Random(20261111).shuffle(pending)
rows = []
for n, (cell, candidate, question) in enumerate(pending, 1):
    trial = f't{n:02d}'
    packet = (PREVIOUS / cell['input_path']).read_bytes()
    assert sha(packet) == cell['input_sha256']
    assert packet == (ROOT / 'benchmark/v0.1-framing' / cell['source_packet_path']).read_bytes()
    request = question.encode('utf-8') + b'\n\n' + packet
    (RUN / 'inputs' / (trial + '.md')).write_bytes(packet)
    (RUN / 'requests' / (trial + '.txt')).write_bytes(request)
    rows.append({'trial_id':trial, 'source_cell_id':cell['trial_id'], 'stimulus_id':cell['stimulus_id'],
                 'family_id':cell['family_id'], 'coherence_level':cell['coherence_level'],
                 'presentation_order':cell['presentation_order'], 'candidate':candidate, 'question':question,
                 'source_packet_path':cell['source_packet_path'], 'input_path':f'inputs/{trial}.md',
                 'input_sha256':sha(packet), 'request_path':f'requests/{trial}.txt', 'request_sha256':sha(request),
                 'model_requested':'gpt-6-luna','effort_requested':'max','repeat':1})
assert len(rows)==36 and len({(r['stimulus_id'],r['candidate']) for r in rows})==36
(RUN / 'TRIALS.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
(RUN / 'RUN.json').write_text(json.dumps({'status':'prepared','planned_trials':36,'input_cells':18,
    'candidates_per_cell':2,'repeats_per_prompt':1,'requested_model':'gpt-6-luna','requested_effort':'max',
    'model_sampling_seed':None,'temperature':None,'dispatch_order_seed':20261111,
    'execution_mode':'fresh Codex CLI processes; remote OpenAI inference; no local model',
    'memories_feature':False,'memory_use':False,'memory_generate':False,'shell_tools':False,
    'project_doc_max_bytes':0,'ignore_user_config':True,'no_daemon':True,
    'human_calibration':'not_obtained; exploratory waiver retained','benchmark_modified':False,
    'previous_six_trials':'scope deviation retained separately, not merged or reused',
    'mode_change':'Desktop subagent runtime still injected cached memory after config disabled; fresh CLI required.',
    'source_commit':'3d1cca13288777b86bcc46dc72a76db023a4c1b2'},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'input_cells':18,'candidate_prompts':36,'repeats':1},ensure_ascii=False))
