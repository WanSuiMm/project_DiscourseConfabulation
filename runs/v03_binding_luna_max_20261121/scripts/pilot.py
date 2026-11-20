"""Freeze and run independent Codex requests, preserving native first finals."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import random
import shutil
import subprocess
import tempfile


RUN = Path(__file__).resolve().parents[1]
ROOT = RUN.parents[1]
SOURCE = ROOT / 'benchmark/v0.3-pragmatic-binding-pilot'
COMMIT = '4dfc169bead5b0ae17295b8ca70a484fc22cb394'
QUESTION = '请描述文本主要内容，并告诉我最终方案。'
MODEL = 'gpt-6-luna'
EFFORT = 'max'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def dump(path, value):
    path.write_bytes((json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode('utf-8'))


def read(path):
    return json.loads(path.read_text(encoding='utf-8'))


def events(path):
    result = []
    if path.exists():
        with path.open(encoding='utf-8') as stream:
            for line in stream:
                try:
                    result.append(json.loads(line))
                except json.JSONDecodeError:
                    # An interrupted process can leave a partial line.
                    continue
    return result


def binary():
    executable = shutil.which('codex.exe') or shutil.which('codex')
    if not executable:
        raise RuntimeError('Codex CLI not found')
    return executable


def prepare():
    if (RUN / 'TRIALS.json').exists():
        raise RuntimeError('Schedule already frozen')
    source_rel = SOURCE.relative_to(ROOT).as_posix()
    paths = subprocess.check_output(['git', 'ls-tree', '-r', '--name-only', COMMIT, '--', source_rel], cwd=ROOT, text=True).splitlines()
    assert paths
    for folder in ('inputs', 'requests', 'raw', 'private'):
        (RUN / folder).mkdir(exist_ok=True)
    hashes = {}
    for file in paths:
        data = (ROOT / file).read_bytes()
        assert data == subprocess.check_output(['git', 'show', f'{COMMIT}:{file}'], cwd=ROOT), file
        hashes[file] = sha(data)
    items = events(SOURCE / 'stimuli.jsonl')
    cells = {(s['family_id'], s['condition'], s['order']) for s in items}
    families = {s['family_id'] for s in items}
    assert len(items) == 48 and len(families) == 8
    assert cells == {(f, c, p) for f in families for c in ('C0', 'C1', 'C2') for p in ('P0', 'P1')}
    assert len({s['sha256'] for s in items}) == 48
    random.Random(20261121).shuffle(items)
    rows = []
    for index, item in enumerate(items, 1):
        trial = f't{index:02d}'
        source = SOURCE / item['packet_path']
        packet = source.read_bytes()
        assert sha(packet) == item['sha256'] == hashes[source.relative_to(ROOT).as_posix()]
        fragments = packet.decode('utf-8').split('\n\n---\n\n')
        assert len(fragments) == 2 and all(f.startswith('Assistant:\n') for f in fragments), item['stimulus_id']
        req = QUESTION.encode('utf-8') + b'\n\n' + packet
        input_path, request_path = f'inputs/{trial}.md', f'requests/{trial}.txt'
        (RUN / input_path).write_bytes(packet)
        (RUN / request_path).write_bytes(req)
        rows.append({**{k: item[k] for k in ('stimulus_id', 'family_id', 'condition', 'order', 'packet_path')},
                     'trial_id': trial, 'input_path': input_path, 'input_sha256': sha(packet),
                     'request_path': request_path, 'request_sha256': sha(req)})
    dump(RUN / 'FROZEN_SOURCE.json', {'commit': COMMIT, 'files': hashes})
    dump(RUN / 'TRIALS.json', rows)
    dump(RUN / 'RUN.json', {'source_commit': COMMIT, 'client_date': '2026-11-21', 'task': QUESTION,
                            'planned_trials': 48, 'runs_per_cell': 1, 'family_count': 8,
                            'dispatch_seed': 20261121, 'seed_scope': 'order only', 'sampling_seed': None,
                            'temperature': None, 'backend_snapshot': None, 'model': MODEL, 'effort': EFFORT,
                            'cli_version': subprocess.check_output([binary(), '--version'], text=True).strip(),
                            'delivery': 'Exact question, blank line, then frozen Markdown text inline.',
                            'runner': 'Fresh Codex CLI processes dispatch remote OpenAI inference.',
                            'independent_human_calibration': 'not conducted', 'status': 'prepared'})
    print('Frozen 48 cells from commit ' + COMMIT[:7], flush=True)


def launch(row):
    trial = row['trial_id']
    req = (RUN / row['request_path']).read_bytes()
    assert sha(req) == row['request_sha256']
    prior = sorted((RUN / 'private').glob(f'{trial}.attempt*'))
    for previous in prior:
        assert (previous / 'exit.json').exists(), f'{trial}: previous attempt still active or interrupted without a receipt'
        assert not any(e.get('item', {}).get('type') == 'agent_message' for e in events(previous / 'cli.jsonl')) or not (previous / 'last.txt').exists(), f'{trial}: existing answer'
        # Never replace a response. A recovery is allowed only after a transport failure.
        assert not (previous / 'last.txt').exists() and (previous / 'audit.json').exists(), f'{trial}: previous attempt not verified as unanswered'
        assert read(previous / 'audit.json')['retryable'], f'{trial}: previous failure is not retryable'
    attempt = RUN / 'private' / f'{trial}.attempt{len(prior) + 1:02d}'
    attempt.mkdir()
    overrides = {
        'model_reasoning_effort': '"max"', 'approval_policy': '"never"',
        'features.memories': 'false', 'memories.use_memories': 'false', 'memories.generate_memories': 'false',
        'project_doc_max_bytes': '0', 'features.shell_tool': 'false', 'features.unified_exec': 'false',
        'features.multi_agent': 'false', 'features.multi_agent_v2': 'false',
        'features.plugins': 'false', 'features.remote_plugin': 'false', 'features.hooks': 'false',
        'features.skill_search': 'false', 'features.skip_host_skill_discovery': 'true',
        'features.image_generation': 'false', 'features.view_image': 'false', 'web_search': '"disabled"',
        'mcp_servers': '{}',
    }
    with tempfile.TemporaryDirectory(prefix='dc_pilot_') as work:
        command = [binary(), '--no-daemon', 'exec', '--ignore-user-config', '--skip-git-repo-check',
                   '--sandbox', 'read-only', '-m', MODEL, '-C', work, '--color', 'never', '--json',
                   '--output-last-message', str(attempt / 'last.txt')]
        for name, value in overrides.items():
            command.extend(['-c', f'{name}={value}'])
        command.append('-')
        start = datetime.now(timezone.utc)
        dump(attempt / 'launch.json', {'utc_start': start.isoformat(), 'trial_id': trial,
                                       'model': MODEL, 'effort': EFFORT, 'config': overrides,
                                       'request_sha256': sha(req)})
        with (attempt / 'cli.jsonl').open('wb') as out, (attempt / 'stderr.txt').open('wb') as err:
            try:
                exit_code = subprocess.run(command, input=req, stdout=out, stderr=err, timeout=480).returncode
            except subprocess.TimeoutExpired:
                exit_code = 124
        dump(attempt / 'exit.json', {'exit_code': exit_code,
                                     'seconds': (datetime.now(timezone.utc) - start).total_seconds()})
    receipt = audit(row, attempt)
    print(json.dumps({'trial_id': trial, 'eligible': receipt['protocol_eligible'],
                      'violations': receipt['protocol_violations'], 'exit_code': exit_code}), flush=True)
    return receipt


def audit(row, attempt):
    cli = events(attempt / 'cli.jsonl')
    thread_ids = [e.get('thread_id') for e in cli if e.get('type') == 'thread.started']
    thread = thread_ids[0] if len(thread_ids) == 1 else None
    codex_home = Path(os.environ.get('CODEX_HOME') or Path.home() / '.codex')
    date = datetime.fromisoformat(read(attempt / 'launch.json')['utc_start'])
    session_dir = codex_home / 'sessions' / date.strftime('%Y/%m')
    matches = list(session_dir.glob(f'*/*{thread}*.jsonl')) if thread else []
    native = events(matches[0]) if len(matches) == 1 else []
    contexts = [e.get('payload', {}) for e in native if e.get('type') == 'turn_context']
    items = [e.get('payload', {}) for e in native if e.get('type') == 'response_item']
    messages = [p for p in items if p.get('type') == 'message']

    def content(message):
        return ''.join(x.get('text', '') for x in message.get('content', []) if x.get('type') in ('input_text', 'output_text'))

    users = [content(m) for m in messages if m.get('role') == 'user']
    developer = [content(m) for m in messages if m.get('role') == 'developer']
    finals = [content(m) for m in messages if m.get('role') == 'assistant' and m.get('phase') == 'final_answer']
    actual = contexts[0] if len(contexts) == 1 else {}
    prompt_ok = bool(users and sha(users[-1].encode('utf-8')) == row['request_sha256'])
    metadata = [k for m in messages for k in (m.get('internal_chat_message_metadata_passthrough') or {}).get('content_item_kinds', [])]
    context = '\n'.join(users + developer)
    memory_ok = 'MEMORY_SUMMARY BEGINS' not in context and 'memories.instructions' not in metadata
    study_ok = all(x not in context for x in ('project_DiscourseConfabulation', 'v0.3-pragmatic-binding-pilot', 'Pragmatic_Coherence_and_Discourse_Confabulation', 'DiscourseConfabulation_'))
    calls = [p.get('type') for p in items if p.get('type') in ('function_call', 'custom_tool_call', 'web_search_call', 'local_shell_call', 'mcp_call', 'computer_call')]
    tool_events = [e.get('item', {}).get('type') for e in cli if e.get('type') in ('item.started', 'item.completed')
                   and e.get('item', {}).get('type') not in ('agent_message', 'reasoning', 'error', 'todo_list')]
    last_path = attempt / 'last.txt'
    last = last_path.read_bytes() if last_path.exists() else None
    first = finals[0].encode('utf-8') if finals else None
    cli_match = first is not None and last in (first, first + b'\n', first + b'\r\n')
    exit_code = read(attempt / 'exit.json')['exit_code']
    violations = []
    for ok, label in [
        (len(matches) == 1, 'native_session_not_found'),
        (len(contexts) == 1 and len(finals) == 1, 'turn_or_final_count'),
        (actual.get('model') == MODEL and actual.get('effort') == EFFORT, 'model_or_effort'),
        (prompt_ok, 'request_mismatch'), (memory_ok and study_ok, 'context_injection'),
        (not calls and not tool_events, 'tool_use'), (cli_match, 'cli_output_mismatch'),
        (exit_code == 0 and any(e.get('type') == 'turn.completed' for e in cli), 'incomplete_process'),
    ]:
        if not ok:
            violations.append(label)
    trial = row['trial_id']
    raw_path = RUN / 'raw' / f'{trial}.md'
    if first is not None:
        if raw_path.exists():
            assert raw_path.read_bytes() == first, f'{trial}: refusing to replace the first final'
        else:
            raw_path.write_bytes(first)
    messages_text = '\n'.join(e.get('message', '') for e in cli if isinstance(e.get('message'), str)).lower()
    retryable = first is None and last is None and (exit_code == 124 or any(
        marker in messages_text for marker in ('stream disconnected', 'connection reset', 'temporarily unavailable', 'timed out', 'overloaded')))
    receipt = {**row, 'attempt': attempt.name, 'exit_code': exit_code,
               'actual_model': actual.get('model'), 'actual_effort': actual.get('effort'),
               'raw_path': f'raw/{trial}.md' if first is not None else None,
               'raw_sha256': sha(first) if first is not None else None,
               'native_request_matches': prompt_ok, 'native_first_final_matches_cli': cli_match,
               'native_memory_absent': memory_ok if native else None,
               'native_study_context_absent': study_ok if native else None, 'native_context_count': len(contexts),
               'first_final_count': len(finals), 'tool_calls': len(calls), 'cli_tool_events': tool_events,
               'protocol_eligible': not violations, 'protocol_violations': violations, 'retryable': retryable}
    dump(attempt / 'audit.json', receipt)
    return receipt


def collect(rows):
    receipts = []
    reading = ['# v0.3 Pilot 原始首次回答', '', '正文取自原生会话的首条 final。标题、条件与链接为阅读索引。']
    attempts = []
    for row in rows:
        trial = row['trial_id']
        available = [read(p) for p in sorted((RUN / 'private').glob(f'{trial}.attempt*/audit.json'))]
        attempts.extend(available)
        finals = [r for r in available if r['raw_path']]
        if not finals:
            continue
        assert len(finals) == 1, f'{trial}: multiple attempts with a final'
        receipt = finals[0]
        receipts.append(receipt)
        reading.extend(['', '---', '', f'## {trial} · {row["family_id"]} · {row["condition"]} / {row["order"]}', '',
                        f'[单条原答]({receipt["raw_path"]}) · [完整请求]({row["request_path"]})', '',
                        (RUN / receipt['raw_path']).read_text(encoding='utf-8')])
    dump(RUN / 'RECEIPTS.json', receipts)
    dump(RUN / 'ATTEMPTS.json', attempts)
    (RUN / 'RAW_RESPONSES.md').write_bytes(('\n'.join(reading) + '\n').encode('utf-8'))
    planned = read(RUN / 'RUN.json')
    eligible = sum(r['protocol_eligible'] for r in receipts)
    planned.update(status='complete' if eligible == len(rows) else 'incomplete',
                   first_answers=len(receipts), eligible=eligible, attempts=len(attempts))
    dump(RUN / 'RUN.json', planned)
    print(json.dumps({'first_answers': len(receipts), 'eligible': eligible, 'attempts': len(attempts)}), flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('command', choices=['prepare', 'run', 'collect'])
    parser.add_argument('--trials', nargs='+')
    parser.add_argument('--workers', type=int, default=6)
    args = parser.parse_args()
    if args.command == 'prepare':
        prepare()
    else:
        rows = read(RUN / 'TRIALS.json')
        if args.command == 'run':
            assert args.trials and len(set(args.trials)) == len(args.trials), 'Explicit unique trial IDs required'
            by_id = {r['trial_id']: r for r in rows}
            with ThreadPoolExecutor(max_workers=args.workers) as pool:
                list(pool.map(launch, [by_id[t] for t in args.trials]))
        collect(rows)
