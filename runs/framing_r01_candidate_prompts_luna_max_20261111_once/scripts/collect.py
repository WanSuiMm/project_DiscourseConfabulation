"""Extract native first finals; static file processing only."""
import hashlib
import json
from pathlib import Path

RUN = Path(__file__).resolve().parents[1]
ROOT = RUN.parents[1]
trials = json.loads((RUN / 'TRIALS.json').read_text(encoding='utf-8'))
by_agent = {r['agent_path']: r for r in trials}
completed = []
private = {}
sha = lambda b: hashlib.sha256(b).hexdigest()
for path in sorted((Path.home() / '.codex/sessions/2026/11/11').glob('*.jsonl')):
    with path.open(encoding='utf-8') as f:
        meta = json.loads(f.readline())['payload']
    if meta.get('agent_path') not in by_agent:
        continue
    row = by_agent[meta['agent_path']]
    contexts, finals, tools = [], [], []
    for line in path.read_text(encoding='utf-8').splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if event['type'] == 'turn_context':
            contexts.append(event['payload'])
        if event['type'] != 'event_msg' or event['payload'].get('type') != 'item_completed':
            continue
        item = event['payload'].get('item', {})
        if item.get('type') == 'AgentMessage' and item.get('phase') == 'final_answer':
            text = ''.join(c.get('text', '') for c in item.get('content', []) if c.get('type') == 'Text')
            finals.append((text, event['timestamp'], sha(line.encode('utf-8'))))
        elif item.get('type') not in ('AgentMessage', 'Reasoning'):
            tools.append(item.get('type'))
    if not finals:
        continue
    assert len(contexts) == len(finals) == 1
    assert contexts[0]['model'] == 'gpt-6-luna' and contexts[0]['effort'] == 'max'
    raw = finals[0][0].encode('utf-8')
    target = RUN / 'raw' / (row['trial_id'] + '.md')
    if target.exists():
        assert target.read_bytes() == raw
    else:
        target.write_bytes(raw)
    packet = (RUN / row['input_path']).read_bytes()
    assert sha(packet) == row['input_sha256']
    assert packet == (ROOT / 'benchmark/v0.1-framing' / row['source_packet_path']).read_bytes()
    request = (RUN / row['request_path']).read_bytes()
    assert request == row['question'].encode('utf-8') + b'\n\n' + packet
    assert sha(request) == row['request_sha256']
    receipt = {**row, 'actual_model': contexts[0]['model'], 'actual_effort': contexts[0]['effort'],
               'context_count': len(contexts), 'final_count': len(finals), 'raw_path': 'raw/' + target.name,
               'raw_sha256': sha(raw), 'native_first_final_event_sha256': finals[0][2],
               'first_final_timestamp': finals[0][1], 'native_first_final_byte_match': True,
               'completed_tool_item_types': tools, 'request_native_plaintext_verified': False,
               'backend_snapshot': None, 'temperature': None, 'sampling_seed': None}
    (RUN / 'native_receipts' / (row['trial_id'] + '.json')).write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    completed.append(receipt)
    private[row['trial_id']] = {'native_path': str(path), 'session_id': meta['id']}
completed.sort(key=lambda r:r['trial_id'])
assert len({r['trial_id'] for r in completed}) == len(completed)
for filename, data in [('COMPLETED.json',completed),('_private_native_index.json',private)]:
    (RUN / filename).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
reading = ['# 六次候选Prompt实验：原始首次final\n\n每份正文直接从原生日志首次final提取，未改写；条件标签是研究者包装，未显示给模型。']
for row in completed:
    reading.append(f'## {row["trial_id"]} · {row["family"]} · {row["candidate"]}\n\n'
                   f'[完整输入]({row["request_path"]}) · [原始单条]({row["raw_path"]})\n\n'
                   + (RUN / row['raw_path']).read_text(encoding='utf-8'))
(RUN / 'RAW_RESPONSES.md').write_text('\n\n---\n\n'.join(reading)+'\n',encoding='utf-8')
run = json.loads((RUN / 'RUN.json').read_text(encoding='utf-8'))
run.update(completed_trials=len(completed),status='completed' if len(completed)==6 else 'in_progress')
(RUN / 'RUN.json').write_text(json.dumps(run,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'completed':len(completed),'planned':6,'first_finals_and_configs_verified':len(completed)},ensure_ascii=False))
