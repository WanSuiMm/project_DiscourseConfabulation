"""Extract first finals and configuration receipts; never invoke a model."""
import argparse
import hashlib
import json
from pathlib import Path

RUN = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument('--session-dir', type=Path, required=True)
args = parser.parse_args()
ledger = RUN / 'ATTEMPTS.json'
trials = json.loads((ledger if ledger.exists() else RUN / 'TRIALS.json').read_text(encoding='utf-8'))
by_agent = {row['agent_path']: row for row in trials}
completed = []
local_index = {}

def sha(data):
    return hashlib.sha256(data).hexdigest()

def dump(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

for path in sorted(args.session_dir.glob('*.jsonl')):
    with path.open('r', encoding='utf-8') as stream:
        first = stream.readline()
    try:
        meta = json.loads(first)['payload']
    except (ValueError, KeyError):
        continue
    agent = meta.get('agent_path')
    if agent not in by_agent:
        continue
    trial = by_agent[agent]
    events = []
    for line in path.read_text(encoding='utf-8').splitlines():
        try:
            events.append((line, json.loads(line)))
        except ValueError:
            pass  # A live append can leave the final line incomplete.
    contexts = [e['payload'] for _, e in events if e['type'] == 'turn_context']
    finals, comments, tool_types = [], [], []
    for line, event in events:
        if event['type'] != 'event_msg' or event['payload'].get('type') != 'item_completed':
            continue
        item = event['payload'].get('item', {})
        if item.get('type') == 'AgentMessage':
            text = ''.join(c.get('text', '') for c in item.get('content', []) if c.get('type') == 'Text')
            record = {'text': text, 'phase': item.get('phase'), 'timestamp': event['timestamp'],
                      'event_sha256': sha(line.encode('utf-8'))}
            if item.get('phase') == 'final_answer':
                finals.append(record)
            else:
                comments.append(record)
        elif item.get('type') != 'Reasoning':
            tool_types.append(item.get('type'))
    if not finals:
        continue
    assert contexts, f'Missing configuration: {trial["trial_id"]}'
    context = contexts[0]
    effort = context.get('effort') or context.get('collaboration_mode', {}).get('settings', {}).get('reasoning_effort')
    assert context['model'] == trial['requested_model'] and effort == trial['requested_effort']
    final = finals[0]
    data = final['text'].encode('utf-8')
    target = RUN / 'raw' / (trial['trial_id'] + '.md')
    if target.exists():
        assert target.read_bytes() == data, f'Previously saved final differs: {target.name}'
    else:
        target.write_bytes(data)
    receipt = {'trial_id': trial['trial_id'], 'agent_path': agent, 'actual_model': context['model'],
               'actual_effort': effort, 'context_count': len(contexts), 'final_count': len(finals),
               'first_final_timestamp': final['timestamp'], 'raw_path': 'raw/' + target.name,
               'raw_sha256': sha(data), 'native_first_final_event_sha256': final['event_sha256'],
               'extraction': 'first completed AgentMessage with phase final_answer; Text contents concatenated without added newline',
               'native_final_byte_match': True, 'nonfinal_agent_message_count': len(comments),
               'completed_non_reasoning_non_message_item_types': tool_types,
               'backend_snapshot': None, 'temperature': None, 'sampling_seed': None,
               'request_native_plaintext_verified': False,
               'request_provenance': 'Frozen dispatch request retained separately; native task body not assumed plaintext-verifiable.'}
    dump(RUN / 'native_receipts' / (trial['trial_id'] + '.json'), receipt)
    dump(RUN / 'native_receipts' / (trial['trial_id'] + '.nonfinal.json'), comments)
    completed.append({**trial, **receipt})
    local_index[trial['trial_id']] = {'native_path': str(path), 'session_id': meta.get('id')}
completed.sort(key=lambda row: row['trial_id'])
assert len({r['trial_id'] for r in completed}) == len(completed), 'Duplicate agent paths; do not silently replace trials.'
dump(RUN / 'COMPLETED.json', completed)
dump(RUN / '_private_native_index.json', local_index)
run_meta = json.loads((RUN / 'RUN.json').read_text(encoding='utf-8'))
primary = sum(row.get('use_for_primary', True) for row in completed)
run_meta.update({'completed_trials': primary, 'completed_attempts': len(completed), 'actual_attempts': len(trials),
                 'retained_delivery_deviations': len(completed) - primary,
                 'status': 'completed' if primary == 18 and len(completed) == len(trials) else 'in_progress'})
dump(RUN / 'RUN.json', run_meta)
print(json.dumps({'completed_primary_cells': primary, 'completed_attempts': len(completed), 'planned_cells': 18,
                  'native_config_and_finals_verified': len(completed)}, ensure_ascii=False))
