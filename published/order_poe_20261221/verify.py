"""Check the public answer projection without model access."""
import csv
from collections import Counter
import hashlib
import json
from pathlib import Path

root = Path(__file__).resolve().parent
arms = ('p0c0', 'p0c2', 'p1c0', 'p1c2', 'poe0', 'poe2')
missing = {
    ('14B', 'pu28', 'p1c0'): 'length',
    ('14B', 'pu56', 'poe2'): 'length',
    ('8B', 'pu66', 'p0c0'): 'markers',
    ('8B', 'pu77', 'poe0'): 'markers',
    ('8B', 'pu85', 'p1c0'): 'markers',
}
with (root / 'paired.tsv').open(encoding='utf8') as f:
    labels = {(r['model'], r['case'], a): r[a]
              for r in csv.DictReader(f, delimiter='\t') for a in arms}
assert set(labels) == {(m, f'pu{i:02d}', a) for m in ('3B', '8B', '14B')
                       for i in range(1, 91) for a in arms}
seen = set()
statuses = Counter()
with (root / 'answers.jsonl').open(encoding='utf8') as f:
    for line in f:
        x = json.loads(line)
        k = x['model'], x['case'], x['arm']
        assert k not in seen and x['seed'] == 20261221 + int(k[1][2:]), k
        assert hashlib.sha256(x['answer'].encode()).hexdigest() == x['answer_sha'], k
        assert x['status'] == missing.get(k, 'ok'), k
        assert (labels[k] == 'NA') == (k in missing), k
        assert bool(x['answer'].strip()) == (k not in missing), k
        seen.add(k)
        statuses[x['status']] += 1
assert seen == set(labels)
print(len(seen), dict(statuses))
