"""Tabulate archived first readings. No model calls, new labels or file writes."""
import csv
import random
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
NAMES = ('p0c0', 'p0c2', 'p1c0', 'p1c2', 'poe0', 'poe2')
CODES = ('A1', 'A2', 'M', 'I', 'C', 'W', 'N', 'U', 'NA')


def interval(values):
    """R13/R14 paired percentile convention. One draw of n scenes per sample."""
    n = len(values)
    rng = random.Random(20261221)
    samples = sorted(sum(rng.choices(values, k=n)) for _ in range(50_000))
    def percentile(q):
        h = (len(samples) - 1) * q
        j = int(h)
        return (samples[j] + (h - j) * (samples[j + 1] - samples[j])) * 100 / n
    return percentile(.025), percentile(.975)


def extract():
    with (ROOT / 'paired.tsv').open(encoding='utf-8') as f:
        rows = list(csv.DictReader(f, delimiter='\t'))
    groups = defaultdict(list)
    for row in rows:
        assert all(row[k] in CODES for k in NAMES)
        groups[row['group'], row['model']].append(row)
    assert len(groups) == 9 and len(rows) == 270
    assert sum(row[k] == 'NA' for row in rows for k in NAMES) == 5
    for (task, size), items in groups.items():
        assert len(items) == len({r['case'] for r in items}) == (54 if task == 'RR' else 18)
        # P1 vs PoE requires four cells. UD also compares to the two-order mean.
        relevant = NAMES if task == 'UD' else NAMES[2:]
        paired = [r for r in items if all(r[k] != 'NA' for k in relevant)]
        complete = [r for r in items if all(r[k] != 'NA' for k in NAMES)]
        panels = [('paired', paired), ('six_cells', complete), ('all_available', items)]
        for mode, group in panels:
            for idx, method in enumerate(('P0', 'P1', 'Order-PoE')):
                names = NAMES[idx * 2:idx * 2 + 2]
                both = group if mode == 'all_available' else [
                    r for r in group if all(r[k] != 'NA' for k in names)]
                for opening, arm in zip(('C0', 'C2'), names):
                    c = Counter(r[arm] for r in both)
                    valid = len(both) - c['NA']
                    yield (task, size, mode, method, opening, valid, *(c[k] for k in CODES),
                           c['A1'] + c['A2'])
        if task == 'UD':
            continue
        def delta(row, col):
            return int(row[col + '2'] == 'A1') - int(row[col + '0'] == 'A1')
        p1 = [delta(r, 'p1c') for r in paired]
        poe = [delta(r, 'poe') for r in paired]
        dif = [x - y for x, y in zip(p1, poe)]
        lo, hi = interval(dif)
        n = len(paired)
        print(f'{task} {size:3s} n={n}  P1 {sum(p1):+d}  PoE {sum(poe):+d}  '
              f'shrink {100*sum(dif)/n:+.1f} pp  95% [{lo:+.1f}, {hi:+.1f}]')


if __name__ == '__main__':
    rows = list(extract())
    with (ROOT / 'counts.tsv').open(encoding='utf-8') as f:
        counts = list(csv.reader(f, delimiter='\t'))
    assert counts[0] == ['group', 'model', 'sample', 'method', 'opening', 'valid',
                         *CODES, 'single']
    assert counts[1:] == [list(map(str, row)) for row in rows]
    print('Verified', len(rows), 'count rows against paired.tsv.')
