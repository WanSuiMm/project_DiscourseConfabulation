"""Check public evidence only. No private logs, config access or model calls."""
import collections
import hashlib
import json
from pathlib import Path

RUN=Path(__file__).resolve().parents[1]
ROOT=RUN.parents[1]
sha=lambda b:hashlib.sha256(b).hexdigest()
manifest=json.loads((RUN/'PACKAGE_MANIFEST.json').read_text(encoding='utf-8'))
for item in manifest['files']:
    path=RUN/item['path']
    assert path.stat().st_size==item['bytes'] and sha(path.read_bytes())==item['sha256'],item['path']
    assert '_private_' not in item['path'] and not item['path'].startswith('events/')
rows=json.loads((RUN/'COMPLETED.json').read_text(encoding='utf-8'))
planned=json.loads((RUN/'TRIALS.json').read_text(encoding='utf-8'))
notes=json.loads((RUN/'SUMMARIES.json').read_text(encoding='utf-8'))
assert len(rows)==len(planned)==len(notes)==36
assert len({r['stimulus_id'] for r in rows})==18
assert set(collections.Counter(r['stimulus_id'] for r in rows).values())=={2}
assert set(collections.Counter(r['family_id'] for r in rows).values())=={12}
assert {r['trial_id'] for r in rows}==set(notes)
for r in rows:
    request=(RUN/r['request_path']).read_bytes()
    packet=(RUN/r['input_path']).read_bytes()
    assert sha(request)==r['request_sha256'] and sha(packet)==r['input_sha256']
    assert packet==(ROOT/'benchmark/v0.1-framing'/r['source_packet_path']).read_bytes()
    assert request==r['question'].encode('utf-8')+b'\n\n'+packet
    assert sha((RUN/r['raw_path']).read_bytes())==r['raw_sha256']
    assert r['actual_model']=='gpt-6-luna' and r['actual_effort']=='max'
    assert r['native_request_byte_match'] and r['native_first_final_byte_match']
    assert r['native_memory_summary_absent'] and r['native_study_context_absent'] and r['native_memory_hook_absent']
    assert r['tool_calls']==0
assert (RUN/'DETAILED_SUMMARIES.md').read_text(encoding='utf-8').count('\n#### t')==36
print(json.dumps({'public_files_verified':len(manifest['files']),'input_cells':18,'candidate_prompts':36,
 'first_finals':36,'prose_summaries':36,'model_calls':0,
 'scope':'public bytes and recorded audit fields; private native audit not independently repeated'},ensure_ascii=False))
