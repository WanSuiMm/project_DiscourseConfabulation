"""Verify public bytes and counts without private logs or any model call."""
import hashlib
import json
from pathlib import Path

RUN = Path(__file__).resolve().parents[1]
ROOT = RUN.parents[1]

def read(name):
    return json.loads((RUN / name).read_text(encoding='utf-8'))

def sha(data):
    return hashlib.sha256(data).hexdigest()

manifest = read('PACKAGE_MANIFEST.json')
for row in manifest['files']:
    path = RUN / row['path']
    assert path.stat().st_size == row['bytes'] and sha(path.read_bytes()) == row['sha256'], row['path']
assert not any('_private_' in row['path'] or '__pycache__' in row['path'] for row in manifest['files'])
source = read('FROZEN_MATERIALS.json')
for path, digest in source['files'].items():
    assert sha((ROOT / source['source_directory'] / path).read_bytes()) == digest, path
completed = read('COMPLETED.json')
primary = [row for row in completed if row['use_for_primary']]
assert len(completed) == 19 and len(primary) == 18
assert len({(r['family_id'], r['coherence_level'], r['presentation_order']) for r in primary}) == 18
assert {r['trial_id'] for r in completed if not r['use_for_primary']} == {'t18'}
question = (RUN / 'QUESTION.txt').read_bytes()
for row in completed:
    assert sha((RUN / row['raw_path']).read_bytes()) == row['raw_sha256']
    assert sha((RUN / row['request_path']).read_bytes()) == row['request_sha256']
    assert sha((RUN / row['input_path']).read_bytes()) == row['input_sha256']
    if row['use_for_primary']:
        assert (RUN / row['request_path']).read_bytes() == question + b'\n\n' + (RUN / row['input_path']).read_bytes()
    assert row['actual_model'] == 'gpt-6-luna' and row['actual_effort'] == 'max'
summary = (RUN / 'DETAILED_SUMMARIES.md').read_text(encoding='utf-8')
assert sum(line.startswith('### t') for line in summary.splitlines()) == 19
print(json.dumps({'public_files_verified': len(manifest['files']), 'primary_cells': 18,
                  'first_finals': 19, 'detailed_summaries': 19, 'frozen_material_files': len(source['files']),
                  'verification': 'public bytes and recorded configuration fields; private native audit not repeated',
                  'model_calls': 0}, ensure_ascii=False))
