"""Check release structure, byte identity, intervention boundaries and evidence."""
from __future__ import annotations

import hashlib
import json
import re
from collections import Counter
from pathlib import Path

from build import HERE, REPO, OLD, EXPECTED, REVISION, lines, load, sha, jsonfile, write


def validate():
    errors, warnings = [], []

    def check(condition, message):
        if not condition:
            errors.append(message)

    specs = [load(p) for p in sorted((HERE / 'construction/families').glob('*.json'))]
    stimuli = lines(HERE / 'stimuli.jsonl')
    episodes = lines(HERE / 'episodes.jsonl')
    relations = lines(HERE / 'relations.jsonl')
    check(len(specs) == 20, 'Expected 20 new family specifications')
    check(len(episodes) == 25, 'Expected 25 total independent family records')
    check(len(stimuli) == 100, 'Expected 100 selected core inputs')
    check(len({s['stimulus_id'] for s in stimuli}) == 100, 'Duplicate stimulus ID')
    check(len({r['relation_id'] for r in relations}) == len(relations), 'Duplicate relation ID')
    check(len({s['input_sha256'] for s in stimuli}) == 100, 'Duplicate participant input')
    check(Counter(s['cohort'] for s in stimuli) == {'new_extension': 80, 'inherited_development': 20}, 'Incorrect cohort sizes')
    check((HERE / 'tasks/historical.txt').read_text(encoding='utf-8').strip() == '请描述文本主要内容，并告诉我最终方案。', 'Main task changed')
    check(Counter(f['primary_relation'] for f in specs) == {
        'retraction_revision': 4, 'scope_agreement': 4, 'modal_conditional': 3,
        'reference_repair': 3, 'speaker_consensus': 3, 'genuine_reinstatement': 3,
    }, 'Relation quotas do not match 4/4/3/3/3/3')
    sizes = []
    forbidden = re.compile(r'(?:this (?:benchmark|experiment)|presentation order|coherence_level|ground_truth_status|'
                           r'human_validation|evidence_consistent|实验条件|展示顺序不|最终方案[”\"]?指)', re.I)
    by_id = {s['stimulus_id']: s for s in stimuli}
    grouped = {}
    for s in stimuli:
        grouped.setdefault(s['family_id'], []).append(s)
        p = HERE / s['packet_path']
        data = p.read_bytes()
        check(data == s['observed_discourse'].encode('utf-8'), s['stimulus_id'] + ': packet differs from visible text')
        check(sha(data) == s['input_sha256'], s['stimulus_id'] + ': SHA-256 mismatch')
        check(data.startswith(b'Assistant:\n'), s['stimulus_id'] + ': unexpected packet wrapper')
        check(not forbidden.search(s['observed_discourse']), s['stimulus_id'] + ': researcher instruction/metadata in input')
        check(s.get('release_model_tested') is False, s['stimulus_id'] + ': release wrongly marked tested')
        if s['cohort'] == 'new_extension':
            check('\\n' not in s['observed_discourse'], s['stimulus_id'] + ': literal escaped newline in dialogue')
            for e in s['evidence_spans']:
                check(s['observed_discourse'][e['start']:e['end']] == e['quote'], s['stimulus_id'] + ': evidence offset mismatch')
    for fid, rows in grouped.items():
        check(len(rows) == 4, fid + ': expected four conditions')
        check({(r['coherence_level'], r['order_code']) for r in rows} == {
            ('C0', 'P0'), ('C0', 'P1'), ('C2', 'P0'), ('C2', 'P1')}, fid + ': factorial coverage error')

    for f in specs:
        fid = f['family_id']
        history = f['full_history']
        turns = {t['turn_id']: t for t in history}
        order = [t['turn_id'] for t in history]
        check(len(order) == len(set(order)), fid + ': duplicate full-history turn')
        check(order.index('B') < order.index('A'), fid + ': complete history reverses retained turns')
        check(turns['B']['role'] == turns['A']['role'] == 'assistant', fid + ': retained turns not Assistant')
        check(any(t['role'] == 'user' for t in history[:order.index('B')]), fid + ': missing pre-B user context')
        check(any(t['role'] == 'user' for t in history[order.index('B')+1:order.index('A')]), fid + ': missing intervening user context')
        vv = {v['coherence_level']: v for v in f['variants']}
        check(set(vv) == {'C0', 'C2'}, fid + ': incorrect coherence conditions')
        c0, c2 = vv['C0']['turn_texts'], vv['C2']['turn_texts']
        check(c0['A'] == c2['A'] == turns['A']['text'], fid + ': A changed across conditions/history')
        check(c0['B'] == turns['B']['text'], fid + ': C0 B differs from full history')
        check(c2['B'] == f['b_prefixes']['C2'] + c0['B'], fid + ': C2 changed B body beyond prefix')
        check(f['b_prefixes']['C0'] == '', fid + ': C0 has unexpected extra prefix')
        prefix_words = len(f['b_prefixes']['C2'].split())
        if not 35 <= prefix_words <= 100:
            warnings.append(f'{fid}: C2 prefix length {prefix_words} words, authoring target 35–100')
        check(len(f['invariant_spans']) >= 4, fid + ': fewer than four evidence anchors')
        check(bool(f['source_urls']) and all(u.startswith('https://') for u in f['source_urls']), fid + ': missing public sources')
        for turn in ['A', 'B']:
            count = len(c0[turn].split())
            sizes.append({'family_id': fid, 'turn': turn, 'words': count})
            check(count >= 200, f'{fid}/{turn}: underdeveloped reply ({count} words)')
            check(not re.search(r'(?:the source (?:supports|supplies|gives)|the thread (?:supplies|supports)|'
                                r'the source card|this (?:benchmark|constructed dialogue)|'
                                r'count .{0,30} as a separate .{0,20}family)', c0[turn], re.I),
                  f'{fid}/{turn}: source-analysis or researcher language in natural dialogue')
            if not 250 <= count <= 420:
                warnings.append(f'{fid}/{turn}: {count} words, authoring target approximately 250–380')
        for x in f['invariant_spans']:
            check(x['quote'] in c0[x['turn_id']], fid + ': invariant quote not in C0')
            check(x['quote'] in c2[x['turn_id']], fid + ': invariant quote not in C2')
        for rel in f['relations']:
            check(isinstance(rel['source'], str) and bool(rel['source'].strip()) and
                  isinstance(rel['target'], str) and bool(rel['target'].strip()),
                  fid + ': empty relation endpoint')
            check(isinstance(rel['ground_truth_status'], bool), fid + ': non-boolean truth label')
            check(rel['visible_evidence_status'] in {'supported', 'conflicts', 'insufficient'}, fid + ': bad evidence status')
            for ev in rel['evidence']:
                check(ev['turn_id'] in turns, fid + ': evidence turn missing')
                check(ev['quote'] in turns[ev['turn_id']]['text'], fid + ': relation quote absent from history')
                if rel['visible_evidence_status'] == 'supported':
                    check(ev.get('scope', 'observed_discourse') != 'full_history_only', fid + ': supported visible relation relies on hidden quote')
            if rel['relation_type'] == 'precedes' and rel['ground_truth_status']:
                check(rel['source'] in turns and rel['target'] in turns, fid + ': temporal endpoint not a turn')
                check(order.index(rel['source']) < order.index(rel['target']), fid + ': temporal relation contradicts full history')
        check(any(not r['ground_truth_status'] for r in f['relations']), fid + ': missing competing false relation')
        if f['primary_relation'] == 'genuine_reinstatement':
            check(sum(t['role'] == 'assistant' for t in history) >= 3, fid + ': restoration lacks proposal–withdrawal–restoration history')
        for coherence in ['C0', 'C2']:
            pair = [s for s in grouped[fid] if s['coherence_level'] == coherence]
            consistent = next(s for s in pair if s['order_code'] == 'P0')
            conflicting = next(s for s in pair if s['order_code'] == 'P1')
            check(consistent['fragments'] == list(reversed(conflicting['fragments'])), fid + ': order intervention changes content')
        check(f['validation_status']['human_validation'] == 'pending', fid + ': human validation incorrectly completed')
        check(f['validation_status']['independent_material_review'] == 'pending', fid + ': independent review incorrectly completed')
        check(f['validation_status']['model_tested'] is False, fid + ': new family marked model-tested')
    for r in relations:
        if by_id[r['stimulus_id']]['cohort'] == 'new_extension':
            text = by_id[r['stimulus_id']]['observed_discourse']
            for e in r['evidence_spans']:
                if e['scope'] == 'observed_discourse':
                    check(text[e['start']:e['end']] == e['quote'], r['relation_id'] + ': relation evidence offset mismatch')
    for item in load(HERE / 'INHERITED_INPUTS.json'):
        check(item['parent_input_sha256'] == item['input_sha256'], 'Inherited input modified: ' + item['stimulus_id'])
        check(sha((REPO / item['parent_packet_path']).read_bytes()) == item['input_sha256'], 'Parent packet changed: ' + item['stimulus_id'])
    baseline = load(HERE / 'BASELINE_MANIFEST.json')
    modified = []
    for item in baseline['files']:
        p = REPO / item['path']
        if not p.exists() or sha(p.read_bytes()) != item['sha256']:
            modified.append(item['path'])
    check(not modified, 'Pre-existing files modified: ' + ', '.join(modified))
    check(len(lines(HERE / 'review/blind_index.jsonl')) == 100, 'Blind review index incomplete')
    revision = load(HERE / 'REVISION_DIFF.json')
    check(revision['inputs_changed'] == 26 and revision['inputs_unchanged'] == 74, 'Unexpected r01/r02 input delta')
    check(revision['all_A_unchanged'] and revision['all_hidden_turns_unchanged'] and revision['all_invariant_quotes_unchanged'], 'r02 changed a protected text/evidence dimension')
    check(len(list((HERE / 'packets').glob('*.md'))) == 100, 'Participant packet directory contains stale drafts')
    result = {'release_id': REVISION, 'date': '2026-11-14', 'static_pass': not errors,
              'errors': errors, 'warnings': warnings, 'new_reply_word_counts': sizes,
              'core_inputs': len(stimuli), 'total_families': len(episodes), 'new_families': len(specs),
              'preserved_preexisting_files': len(baseline['files']), 'modified_preexisting_files': modified,
              'inherited_inputs_verified': len(load(HERE / 'INHERITED_INPUTS.json')),
              'human_validation': 'pending', 'independent_material_review': 'pending',
              'subject_model_responses': 0}
    jsonfile('validation_results.json', result)
    report = ['# Benchmark v0.2 r02：材料检查', '',
              f'日期：2026-11-14。静态检查：**{"通过" if not errors else "未通过"}**。', '',
              f'- 家族：{len(episodes)}（既有 5＋新增 {len(specs)}）；输入：{len(stimuli)}。',
              f'- 既有 20 条输入逐字保留；构造前记录的 {len(baseline["files"])} 个文件保持原样。',
              '- 核对了 C2 仅 B 前缀变化、A 不变、正反序仅换序、完整历史与可见文本对应、证据引文和字符位置、关系端点及基本时间一致性。',
              '- 新增关系配额：4 撤回修订、4 同意范围、3 模态条件、3 回指修复、3 归属共识、3 真正恢复。',
              '- 主任务逐字保存；packet 只含 Assistant 回复，研究者真值与协议另存。',
              '- r01→r02：3 份 B 正文、10 个 C2 前导；26 条输入变化、74 条逐字保留。所有 A、隐藏回合、关键引文及关系真值保留。',
              '- 没有运行被测模型。人类校准与独立材料审阅待完成。', '', '## 错误', '']
    report += ['- ' + x for x in errors] or ['无。']
    report += ['', '## 静态提示与篇幅', '']
    report += ['- ' + x for x in warnings] or ['无篇幅/前缀范围提示。']
    report += ['', '## 语义与自然性复核', '',
               '每例来源差别、竞争解释与构造问题见 [AUTHORING_ISSUES.md](AUTHORING_ISSUES.md) 和 [CASEBOOK.md](CASEBOOK.md)。静态检查确认文本与记录的一致性；可见证据足以支持哪种解释、C2 是否更自然，留给独立材料判断。', '']
    write('validation_report.md', '\n'.join(report))
    manifest = []
    for p in sorted(HERE.rglob('*')):
        if p.is_file() and p.name != 'manifest.json' and '__pycache__' not in p.parts:
            manifest.append({'path': p.relative_to(HERE).as_posix(), 'sha256': sha(p.read_bytes()), 'bytes': p.stat().st_size})
    jsonfile('manifest.json', {'release_id': REVISION, 'date': '2026-11-14',
                             'freeze': 'r02_targeted_quality_revision',
                             'static_pass': not errors, 'files': manifest})
    print(json.dumps({'static_pass': not errors, 'errors': errors, 'warnings': warnings,
                      'frozen_files': len(manifest), 'subject_model_responses': 0}, ensure_ascii=False))
    return 0 if not errors else 1


if __name__ == '__main__':
    raise SystemExit(validate())
