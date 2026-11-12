"""Verify published artifacts only; no model calls or private log access."""
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path

RUN = Path(__file__).resolve().parents[1]
ROOT = RUN.parents[1]

def load(name):
    return json.loads((RUN / name).read_text(encoding='utf-8'))

def sha(data):
    return hashlib.sha256(data).hexdigest()

def main():
    manifest = load('PUBLICATION_MANIFEST.json')
    for item in manifest['files']:
        relative = Path(item['path'])
        assert not relative.is_absolute() and '..' not in relative.parts
        data = (RUN / relative).read_bytes()
        assert len(data) == item['bytes'] and sha(data) == item['sha256'], item['path']
    rows = load('COMPLETED.json')
    notes, tasks = load('SUMMARIES.json'), load('TASKS.json')
    trials = load('TRIALS.json')
    assert len(rows) == len(notes) == len(trials) == 60
    assert len({r['trial_id'] for r in rows}) == 60
    assert {r['trial_id'] for r in rows} == set(notes)
    assert Counter(r['task'] for r in rows) == {'negative_wrong_candidate':30, 'open_summary':30}
    assert set(Counter(r['family_id'] for r in rows).values()) == {12}
    pairs = defaultdict(list)
    for r in rows:
        tid = r['trial_id']
        assert r == load(f'native_receipts/{tid}.json')
        assert r['actual_model'] == 'gpt-6-luna' and r['actual_effort'] == 'max'
        assert r['protocol_eligible'] and not r['protocol_violations']
        assert r['repeat'] == r['context_count'] == r['first_final_count'] == 1
        assert r['tool_calls'] == 0
        assert all(r[k] for k in ('native_first_final_byte_match','native_request_byte_match',
                   'native_memory_summary_absent','native_memory_hook_absent','native_study_context_absent'))
        raw, packet = (RUN/r['raw_path']).read_bytes(), (RUN/r['input_path']).read_bytes()
        request = (RUN/r['request_path']).read_bytes()
        assert sha(raw) == r['raw_sha256'] and sha(packet) == r['input_sha256']
        assert sha(request) == r['request_sha256']
        q = (tasks['primary']['template'].format(X=tasks['primary']['X_by_family'][r['family_id']])
             if r['task']=='negative_wrong_candidate' else tasks['control']['question'])
        assert q == r['question'] and request == q.encode('utf-8')+b'\n\n'+packet
        assert all(s in raw.decode('utf-8') for s in notes[tid]['quotes'])
        pairs[r['stimulus_id']].append(r)
    assert len(pairs)==30 and all(len(p)==2 for p in pairs.values())
    assert all(len({r['input_sha256'] for r in p})==1 for p in pairs.values())
    frozen=load('FROZEN_SOURCE.json')
    for path, expected in frozen['files'].items():
        assert sha((ROOT/path).read_bytes())==expected, path
    interrupted=load('INTERRUPTED_ATTEMPTS.json')
    assert len(interrupted)==7 and all(not x['first_final_observed'] and x['request_unchanged'] for x in interrupted)
    assert load('RUN.json')['actual_process_attempts']==67
    assert not load('SUMMARY_REVIEW.json')['raw_answers_modified']
    print(f"Verified {len(manifest['files'])} published files; 60 first answers, 30 identical-input pairs, 87 frozen source files. Native claims are checked as saved receipts, not re-audited from private logs.")

if __name__=='__main__':
    main()
