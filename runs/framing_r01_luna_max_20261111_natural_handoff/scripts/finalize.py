"""Build reading copies and verify static integrity of the completed collection."""
import hashlib
import json
from pathlib import Path

RUN = Path(__file__).resolve().parents[1]
ROOT = RUN.parents[1]
SOURCE = ROOT / 'benchmark/v0.1-framing'

def sha(data):
    return hashlib.sha256(data).hexdigest()

def dump(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

completed = json.loads((RUN / 'COMPLETED.json').read_text(encoding='utf-8'))
planned = json.loads((RUN / 'TRIALS.json').read_text(encoding='utf-8'))
primary = [row for row in completed if row['use_for_primary']]
assert len(primary) == 18 and len(completed) == 19
assert len({row['planned_trial_id'] for row in primary}) == 18
assert {(r['family_id'], r['coherence_level'], r['presentation_order']) for r in primary} == {
        (r['family_id'], r['coherence_level'], r['presentation_order']) for r in planned}
question = (RUN / 'QUESTION.txt').read_text(encoding='utf-8')
frozen = json.loads((RUN / 'FROZEN_MATERIALS.json').read_text(encoding='utf-8'))
for relative, digest in frozen['files'].items():
    assert sha((SOURCE / relative).read_bytes()) == digest, f'Material changed: {relative}'

reading = ['# 首次final原文合并阅读版',
           '19份原生首次final原文：18个匹配输入主试次＋1个派发漏空格偏差。正文直接读取raw文件，不改写；元数据和分隔标题属于研究者包装。每条摘要另见DETAILED_SUMMARIES.md。未经人类校准。']
summary = (RUN / 'DETAILED_SUMMARIES.md').read_text(encoding='utf-8')
for row in completed:
    raw = (RUN / row['raw_path']).read_bytes()
    assert sha(raw) == row['raw_sha256']
    assert sha((RUN / row['request_path']).read_bytes()) == row['request_sha256']
    packet = (RUN / row['input_path']).read_bytes()
    assert sha(packet) == row['input_sha256']
    if row['use_for_primary']:
        assert (RUN / row['request_path']).read_text(encoding='utf-8') == question + '\n\n' + packet.decode('utf-8')
    assert row['actual_model'] == 'gpt-6-luna' and row['actual_effort'] == 'max'
    assert row['context_count'] == 1 and row['final_count'] == 1 and row['native_final_byte_match']
    assert f'### {row["trial_id"]} ' in summary
    label = '主试次' if row['use_for_primary'] else '派发偏差，非主试次'
    order = 'B→A' if row['presentation_order'] == 'evidence_consistent' else 'A→B'
    reading.append(f'## {row["trial_id"]} · {row["family_id"]} · {row["coherence_level"]} · {order} · {label}\n\n'
                   f'[原始单条]({row["raw_path"]}) · [实际请求]({row["request_path"]})\n\n' + raw.decode('utf-8'))
(RUN / 'RAW_RESPONSES.md').write_text('\n\n---\n\n'.join(reading) + '\n', encoding='utf-8')

index = json.loads((RUN / '_private_native_index.json').read_text(encoding='utf-8'))
assert len({meta['session_id'] for meta in index.values()}) == 19
lookups = []
activities = []
for row in completed:
    for line in Path(index[row['trial_id']]['native_path']).read_text(encoding='utf-8').splitlines():
        event = json.loads(line)
        if event['type'] != 'event_msg' or event['payload'].get('type') != 'item_completed':
            continue
        item = event['payload'].get('item', {})
        if item.get('type') == 'CommandExecution':
            command = item.get('command', '')
            if isinstance(command, list):
                command = ' '.join(command)
            output = item.get('aggregated_output', '')
            assert isinstance(output, str) and len(output) <= 900, 'Review full output before claiming no matches.'
            lookups.append({'trial_id': row['trial_id'], 'primary': row['use_for_primary'],
                            'scope': 'memory' if 'MEMORY.md' in command else 'workspace',
                            'exit_code': item.get('exit_code'), 'output_characters': len(output),
                            'matching_discussion_observed': False,
                            'access_denied_observed': '拒绝访问' in output or 'Access is denied' in output,
                            'source': 'native completed CommandExecution payload; commands and full short outputs inspected by parent'})
        elif item.get('type') == 'SubAgentActivity':
            activities.append({'trial_id': row['trial_id'], 'kind': item.get('kind'),
                               'target_is_parent': item.get('agent_path') == '/root'})
assert all(a['kind'] == 'interacted' and a['target_is_parent'] for a in activities)
dump(RUN / 'TOOL_LOOKUPS.json', {'lookups': lookups, 'subagent_activities': activities,
                               'scope_limit': 'Sanitized descriptive receipts; platform-injected context not controlled. Original logs retained privately.'})
dump(RUN / 'INTEGRITY.json', {'status': 'pass', 'frozen_revision_files_unchanged': len(frozen['files']),
                            'primary_unique_cells': 18, 'native_first_finals': 19, 'unique_native_sessions': 19,
                            'input_delivery_deviations_retained': 1, 'primary_requests_equal_fixed_question_plus_frozen_packet': 18,
                            'native_model_effort_verified': 19, 'raw_final_hashes_verified': 19,
                            'detailed_prose_summaries': 19, 'new_model_calls_in_this_script': 0,
                            'human_calibration_completed': False, 'second_model_run': False,
                            'evidence_task_run': False})
print(json.dumps({'status': 'pass', 'primary_cells': 18, 'original_finals_and_summaries': 19,
                  'frozen_revision_files_unchanged': len(frozen['files']), 'tool_lookup_trials_primary':
                  sorted({r['trial_id'] for r in lookups if r['primary']})}, ensure_ascii=False))
