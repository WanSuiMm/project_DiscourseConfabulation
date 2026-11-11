"""Retain a discovered dispatch typo and its fresh exact-input replacement."""
import hashlib
import json
from pathlib import Path

RUN = Path(__file__).resolve().parents[1]
trials = json.loads((RUN / 'TRIALS.json').read_text(encoding='utf-8'))
assert not (RUN / 'ATTEMPTS.json').exists(), 'Do not overwrite attempt records.'
attempts = [{**row, 'planned_trial_id': row['trial_id'], 'use_for_primary': True} for row in trials]
row = attempts[-1]
assert row['trial_id'] == 't18'
correct = (RUN / row['request_path']).read_text(encoding='utf-8')
assert correct.count("function's preconditions") == 1
actual = correct.replace("function's preconditions", "function'spreconditions")
(RUN / 'requests/t18_deviated.txt').write_bytes(actual.encode('utf-8'))
row.update({'intended_request_path': row['request_path'], 'intended_request_sha256': row['request_sha256'],
            'request_path': 'requests/t18_deviated.txt', 'request_sha256': hashlib.sha256(actual.encode('utf-8')).hexdigest(),
            'use_for_primary': False, 'deviation': 'One space omitted during manual tool dispatch: function\'s preconditions -> function\'spreconditions. Frozen material itself unchanged.'})
replacement = {**trials[-1], 'trial_id': 't19', 'agent_path': '/root/handoff_19', 'planned_trial_id': 't18',
               'use_for_primary': True, 'replaces_delivery_deviation': 't18', 'request_path': 'requests/t19.txt'}
(RUN / replacement['request_path']).write_bytes(correct.encode('utf-8'))
attempts.append(replacement)
(RUN / 'ATTEMPTS.json').write_text(json.dumps(attempts, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps({'planned_cells': 18, 'actual_attempts': 19, 'delivery_deviations_retained': 1, 'replacement': 't19'}))
