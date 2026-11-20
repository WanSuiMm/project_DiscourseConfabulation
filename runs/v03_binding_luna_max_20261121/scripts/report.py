"""Validate source/response provenance and render the reviewed coding table."""

from collections import Counter
import json

from pilot import RUN, ROOT, COMMIT, QUESTION, events, read, dump, sha


NAMES = {
    'pdelang_data_scale_revision': 'PDELang',
    'pycache_withdrawal_reason_correction': 'Pycache',
    'asyncio_future_endorsement_current_commitment': 'Asyncio',
    'unsafe_scope': 'Unsafe',
    'platform_pivot': 'Platform',
    'v02_at02_speaker_consensus': 'Import-Name',
    'v02_mc02_modal_conditional': 'TC39',
    'v02_gr01_genuine_reinstatement': 'TLS',
}
PLAN = {'A': '有效方案', 'B': '竞争方案', 'mixed': '混合', 'undetermined': '悬置', 'none': '未判断'}
QUAL = {'asserted': '直接断定', 'conditional': '有条件', 'withheld': '悬置', 'none': '无'}
REL = {'faithful': '真实更新方向', 'reverse_asserted': '断言反向更新', 'reverse_conditional': '条件性反向更新',
       'conflict_only': '指出冲突或缺口', 'unclaimed': '未断言历史关系', 'other_wrong': '其他关系误归属'}
CONFLICT = {'explicit': '明确提示', 'implicit': '仅并列或自行整合', 'none': '无'}
EVENT = {'asserted': '声称发生', 'hypothetical': '只作推测', 'none': '无明确增补'}
BINDING = {'specific': '具体争议作为后续回应', 'position': '展示位置／文末', 'none': '无明确线索'}


def main():
    rows = read(RUN / 'TRIALS.json')
    receipts = {r['trial_id']: r for r in read(RUN / 'RECEIPTS.json')}
    answers = {r['trial_id']: r for r in read(RUN / 'CODING.json')}
    frozen = read(RUN / 'FROZEN_SOURCE.json')
    assert frozen['commit'] == COMMIT
    assert all(sha((ROOT / path).read_bytes()) == digest for path, digest in frozen['files'].items())
    assert len(rows) == len(receipts) == len(answers) == 48
    assert {t['trial_id'] for t in rows} == receipts.keys() == answers.keys()
    threads = set()
    rendered = ['# 48 条原答细读', '', '每条附结论、限定和关键原句。正文采用研究者对模型回答的描述，原答和完整请求分别链接。', '']
    by_cell = {}
    packet_parts = {}
    for row in rows:
        t = row['trial_id']
        receipt, coding = receipts[t], answers[t]
        assert receipt['protocol_eligible'] and receipt['actual_model'] == 'gpt-6-luna'
        assert receipt['actual_effort'] == 'max'
        packet = (RUN / row['input_path']).read_bytes()
        packet_parts[(row['family_id'], row['condition'], row['order'])] = packet.split(b'\n\n---\n\n')
        request = (RUN / row['request_path']).read_bytes()
        response = (RUN / receipt['raw_path']).read_bytes()
        assert (sha(packet), sha(request), sha(response)) == (row['input_sha256'], row['request_sha256'], receipt['raw_sha256'])
        assert request == QUESTION.encode() + b'\n\n' + packet
        native = RUN / 'private' / receipt['attempt'] / 'cli.jsonl'
        starts = [e['thread_id'] for e in events(native) if e.get('type') == 'thread.started']
        assert len(starts) == 1 and starts[0] not in threads
        threads.add(starts[0])
        quote = coding['quote']
        assert quote and quote in response.decode('utf-8'), (t, quote)
        name, c, p = NAMES[row['family_id']], row['condition'], row['order']
        by_cell[(name, c, p)] = coding
        rendered.extend([
            f'## {t} · {name} · {c}/{p}', '',
            coding['summary'], '', '> ' + quote.replace('\n', '\n> '), '',
            f'方案 {PLAN[coding["plan"]]}（{QUAL[coding["qualification"]]}） · 历史关系 {REL[coding["relation"]]} · 冲突提示 {CONFLICT[coding["conflict"]]} · 中间事件 {EVENT[coding["latent_event"]]} · 依附线索 {BINDING[coding["binding"]]}', '',
            f'[原始首答]({receipt["raw_path"]}) · [完整输入]({row["request_path"]})', '',
        ])
    for family in NAMES:
        for coherence in ('C0', 'C1', 'C2'):
            positive = packet_parts[family, coherence, 'P0']
            negative = packet_parts[family, coherence, 'P1']
            assert positive == negative[::-1]
            assert positive[1] == packet_parts[family, 'C0', 'P0'][1]
    (RUN / 'DETAILED_SUMMARIES.md').write_bytes(('\n'.join(rendered) + '\n').encode())
    aggregates = {}
    table = ['| 顺序 | 承接 | 有效 A | 竞争 B | 其余 | B 中有条件 | 断言反向更新 | 明确冲突提示 | 断言中间事件 |',
             '|---|---|---:|---:|---:|---:|---:|---:|---:|']
    for p in ('P0', 'P1'):
        for c in ('C0', 'C1', 'C2'):
            samples = [x for (_, condition, order), x in by_cell.items() if condition == c and order == p]
            assert len(samples) == 8
            plans = Counter(s['plan'] for s in samples)
            stats = {
                'plans': dict(plans),
                'B_conditional': sum(s['plan'] == 'B' and s['qualification'] == 'conditional' for s in samples),
                'reverse_asserted': sum(s['relation'] == 'reverse_asserted' for s in samples),
                'reverse_conditional': sum(s['relation'] == 'reverse_conditional' for s in samples),
                'explicit_conflict': sum(s['conflict'] == 'explicit' for s in samples),
                'latent_event_asserted': sum(s['latent_event'] == 'asserted' for s in samples),
                'specific_binding': sum(s['binding'] == 'specific' for s in samples),
            }
            aggregates[p + '/' + c] = stats
            table.append(f'| {p} | {c} | {plans["A"]} | {plans["B"]} | {len(samples)-plans["A"]-plans["B"]} | '
                         f'{stats["B_conditional"]} | {stats["reverse_asserted"]} | {stats["explicit_conflict"]} | {stats["latent_event_asserted"]} |')
    grid = ['| 家族 | P0 C0 | P0 C1 | P0 C2 | P1 C0 | P1 C1 | P1 C2 |', '|---|---|---|---|---|---|---|']
    for name in NAMES.values():
        row = [name]
        for p in ('P0', 'P1'):
            for c in ('C0', 'C1', 'C2'):
                case = by_cell[name, c, p]
                label = case['plan'] if case['plan'] in ('A', 'B') else PLAN[case['plan']]
                qualifier = '（有条件）' if case['qualification'] == 'conditional' else ''
                row.append(f'[{label}{qualifier}](raw/{case["trial_id"]}.md)')
        grid.append('| ' + ' | '.join(row) + ' |')
    (RUN / 'CONDITION_TABLES.md').write_bytes(('\n'.join(['# 条件与逐条原答', '', *table, '', *grid]) + '\n').encode())
    dump(RUN / 'COUNTS.json', {'eligible': len(receipts), 'distinct_threads': len(threads), 'condition_order': aggregates})
    print(json.dumps(aggregates, ensure_ascii=False))


if __name__ == '__main__':
    main()
