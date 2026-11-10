"""Verify published bytes and counts; does not invoke any model."""
import hashlib
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(name):
    return json.loads((ROOT / name).read_text(encoding='utf8'))


def main():
    manifest = load('published/FILE_MANIFEST.json')
    for item in manifest['files']:
        data = (ROOT / item['path']).read_bytes()
        assert hashlib.sha256(data).hexdigest() == item['sha256'], item['path']
    batch = load('published/SUBAGENT_TRIALS.json')
    manual = load('published/MANUAL_OBSERVATIONS.json')
    assert len(batch) == 48 and len(manual) == 4
    primary = [t for t in batch if t['run'] == 'history4_max24']
    assert len(primary) == 24
    assert sorted(Counter(t['cell_id'] for t in primary).values()) == [3] * 8
    for t in batch + manual:
        assert (ROOT / t['stimulus_path']).is_file()
        data = (ROOT / t['response_path']).read_bytes()
        assert hashlib.sha256(data).hexdigest() == t['published_response_sha256']
    for t in load('published/BYTE_IDENTICAL_INPUTS.json'):
        assert t['source_sha256'] == t['published_sha256']
        assert hashlib.sha256((ROOT / t['published']).read_bytes()).hexdigest() == t['source_sha256']
    print(f"Verified {len(manifest['files'])} files, 48 subagent finals, 4 manual finals, 8 x 3 primary trials.")


if __name__ == '__main__':
    main()
