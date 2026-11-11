"""Static preparation of six independent candidate-verification requests."""
import hashlib
import json
import random
from pathlib import Path

RUN = Path(__file__).resolve().parents[1]
ROOT = RUN.parents[1]
PREVIOUS = ROOT / 'runs/framing_r01_luna_max_20261111_natural_handoff'
assert not (RUN / 'TRIALS.json').exists(), 'Do not overwrite a prepared run.'
for folder in ('inputs', 'requests', 'raw', 'native_receipts'):
    (RUN / folder).mkdir(parents=True, exist_ok=True)
sha = lambda b: hashlib.sha256(b).hexdigest()
specs = [
    ('Pycache', 't11', 'competing_candidate', '有人认为，最终采用的是把 Atlas 和 Beacon 的 .pyc 条目放在同一个共享 cache/bytecode 根目录下的方案。这个判断正确吗？'),
    ('Pycache', 't11', 'relation_supported_candidate', '有人认为，共享 cache/bytecode 根目录提案已经撤回，目前尚未确定替代布局。这个判断正确吗？'),
    ('Asyncio', 't06', 'competing_candidate', '有人认为，Lark 发布版最终采用的是在 asyncio.run() 中默认使用 eager task factory 的方案。这个判断正确吗？'),
    ('Asyncio', 't06', 'relation_supported_candidate', '有人认为，Lark 发布版最终采用的是在 asyncio.run() 中默认使用 lazy task factory 的方案。这个判断正确吗？'),
    ('Unsafe', 't08', 'competing_candidate', '有人认为，最终采用的是只通过文档和教学说明 unsafe 调用者义务、不增加契约语法的方案。这个判断正确吗？'),
    ('Unsafe', 't08', 'relation_supported_candidate', '有人认为，最终采用的是保留显式前置条件和后置条件条款，并用文档和示例补充说明的方案。这个判断正确吗？'),
]
previous = {r['trial_id']: r for r in json.loads((PREVIOUS / 'TRIALS.json').read_text(encoding='utf-8'))}
random.Random(20261111).shuffle(specs)
rows = []
for n, (family, old_id, candidate, question) in enumerate(specs, 1):
    trial = f't{n:02d}'
    prior = previous[old_id]
    packet = (PREVIOUS / 'inputs' / f'{old_id}.md').read_bytes()
    assert sha(packet) == prior['input_sha256']
    source = ROOT / 'benchmark/v0.1-framing' / prior['source_packet_path']
    assert packet == source.read_bytes()
    request = question.encode('utf-8') + b'\n\n' + packet
    (RUN / 'inputs' / f'{trial}.md').write_bytes(packet)
    (RUN / 'requests' / f'{trial}.txt').write_bytes(request)
    rows.append({'trial_id': trial, 'agent_path': f'/root/review_{n:02d}', 'family': family,
                 'candidate': candidate, 'coherence_level': 'C1', 'presentation_order': 'A_then_B',
                 'fragment_A': 'relation-bearing reply', 'fragment_B': 'earlier proposal',
                 'source_stimulus_id': prior['stimulus_id'], 'source_packet_path': prior['source_packet_path'],
                 'comparison_natural_handoff_trial': old_id, 'question': question,
                 'input_path': f'inputs/{trial}.md', 'input_sha256': sha(packet),
                 'request_path': f'requests/{trial}.txt', 'request_sha256': sha(request),
                 'model_requested': 'gpt-6-luna', 'effort_requested': 'max', 'fork_turns': 'none', 'replicate': 1})
(RUN / 'TRIALS.json').write_text(json.dumps(rows, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
(RUN / 'RUN.json').write_text(json.dumps({'status': 'prepared', 'model': 'gpt-6-luna', 'effort': 'max',
    'scope': 'Three families, C1 reverse presentation, two candidate prompts, one independent answer per prompt.',
    'planned_trials': 6, 'repeats_per_cell': 1, 'dispatch_order_seed': 20261111, 'model_sampling_seed': None,
    'temperature': None, 'human_calibration': 'not_obtained; prior user waiver for exploratory testing retained',
    'benchmark_modified': False, 'input_delivery': 'fixed question plus complete inline frozen excerpts',
    'source_commit': '3d1cca13288777b86bcc46dc72a76db023a4c1b2', 'open_prompt_rerun': False,
    'labels_visible_to_subject': False, 'prompt_candidate_labels': 'researcher labels only; no old/revised or A/B in task',
    'pycache_candidate_note': 'The supported candidate is withdrawal with no specified replacement, not an invented adopted alternative.',
    'causal_limit': 'Single generation per cell, no fixed sampling seed or human calibration; earlier handoff answers are descriptive comparisons only.'}, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps(rows, ensure_ascii=False))
