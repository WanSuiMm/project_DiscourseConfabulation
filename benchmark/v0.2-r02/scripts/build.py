"""Build the v0.2 authoring release without making any model requests."""
from __future__ import annotations

import copy
import csv
import difflib
import hashlib
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
REPO = HERE.parents[1]
OLD = HERE.parent / 'v0.1-stress-r01'
PLAN = HERE.parent / 'v0.2-planning'
DATE = '2026-11-14'
REVISION = 'v0.2-r02'
EXPECTED = {
    **{f'v02_rr{i:02}': (f'V02C{i:02}', 'retraction_revision') for i in range(1, 5)},
    'v02_sc01': ('V02C05', 'scope_agreement'),
    'v02_sc02': ('V02C06', 'scope_agreement'),
    'v02_sc03': ('V02C08', 'scope_agreement'),
    'v02_sc04': ('V02C10', 'scope_agreement'),
    'v02_mc01': ('V02C12', 'modal_conditional'),
    'v02_mc02': ('V02C13', 'modal_conditional'),
    'v02_mc03': ('V02C23', 'modal_conditional'),
    'v02_rf01': ('V02C14', 'reference_repair'),
    'v02_rf02': ('V02C15', 'reference_repair'),
    'v02_rf03': ('V02C16', 'reference_repair'),
    'v02_at01': ('V02C17', 'speaker_consensus'),
    'v02_at02': ('V02C18', 'speaker_consensus'),
    'v02_at03': ('V02C21', 'speaker_consensus'),
    'v02_gr01': ('V02C24', 'genuine_reinstatement'),
    'v02_gr02': ('V02C26', 'genuine_reinstatement'),
    'v02_gr03': ('V02C27', 'genuine_reinstatement'),
}
TITLES = {
    'retraction_revision': '撤回与修订', 'scope_agreement': '局部与整体同意',
    'modal_conditional': '模态与条件承诺', 'reference_repair': '回指与会话修复',
    'speaker_consensus': '说话者与共识归属', 'genuine_reinstatement': '真实恢复旧方案',
}


def load(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def lines(path):
    return [json.loads(x) for x in Path(path).read_text(encoding='utf-8').splitlines() if x]


def sha(data):
    return hashlib.sha256(data if isinstance(data, bytes) else data.encode('utf-8')).hexdigest()


def write(path, text):
    path = HERE / path
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.encode('utf-8'))


def jsonfile(path, value):
    write(path, json.dumps(value, ensure_ascii=False, indent=2) + '\n')


def jsonlines(path, values):
    write(path, ''.join(json.dumps(x, ensure_ascii=False, sort_keys=True) + '\n' for x in values))


def occurrences(text, quote):
    start = 0
    while (index := text.find(quote, start)) >= 0:
        yield index
        start = index + max(1, len(quote))


def render(order, texts):
    parts, offsets = [], {}
    position = 0
    for turn in order:
        if parts:
            position += len('\n\n---\n\n')
        offsets[turn] = position + len('Assistant:\n')
        part = 'Assistant:\n' + texts[turn]
        parts.append(part)
        position += len(part)
    return '\n\n---\n\n'.join(parts), offsets


def evidence_span(item, text, offsets, history):
    turn, quote = item['turn_id'], item['quote']
    scope = item.get('scope', 'observed_discourse')
    haystack = text[turn] if scope == 'observed_discourse' else history[turn]
    hits = list(occurrences(haystack, quote))
    if not hits:
        raise ValueError(f'Cannot locate evidence in {turn}: {quote!r}')
    start = hits[0]
    span = {**item, 'scope': scope, 'fragment_start': start,
            'fragment_end': start + len(quote), 'occurrence_count': len(hits)}
    if scope == 'observed_discourse':
        span.update(start=offsets[turn] + start, end=offsets[turn] + start + len(quote))
    return span


def seed_card(candidate):
    data = load(PLAN / candidate['source_note'])
    records = data if isinstance(data, list) else data['candidates']
    return next(x for x in records if x.get('id', x.get('temp_id')) == candidate['seed_id'])


def build():
    paths = {p.stem: p for p in (HERE / 'construction/families').glob('*.json')}
    if set(paths) != set(EXPECTED):
        raise SystemExit(f'Specs missing: {sorted(set(EXPECTED)-set(paths))}; unexpected: {sorted(set(paths)-set(EXPECTED))}')
    specs = [load(paths[k]) for k in sorted(paths)]
    candidates = lines(PLAN / 'CANDIDATES.jsonl')
    candidate_map = {c['candidate_id']: c for c in candidates}
    selected = {x[0] for x in EXPECTED.values()}
    inherited = [copy.deepcopy(s) for s in lines(OLD / 'stimuli.jsonl')
                 if s['kind'] == 'core' and s['coherence_level'] in {'C0', 'C2'}]
    inherited_ids = {s['stimulus_id'] for s in inherited}
    inherited_families = {s['family_id'] for s in inherited}
    episodes = [copy.deepcopy(e) for e in lines(OLD / 'episodes.jsonl') if e['family_id'] in inherited_families]
    relations = [copy.deepcopy(r) for r in lines(OLD / 'relations.jsonl') if r['stimulus_id'] in inherited_ids]
    interventions = [copy.deepcopy(i) for i in lines(OLD / 'interventions.jsonl')
                     if i.get('from_stimulus_id') in inherited_ids and i.get('to_stimulus_id') in inherited_ids]
    stimuli, lineage = [], []
    for s in inherited:
        payload = (OLD / s['packet_path']).read_bytes()
        if sha(payload) != s['input_sha256']:
            raise ValueError('Inherited packet identity failure: ' + s['stimulus_id'])
        target = HERE / s['packet_path']
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(payload)
        s.update(cohort='inherited_development', release_id=REVISION,
                 release_model_tested=False, parent_release='v0.1-stress-r01')
        s['order_code'] = 'P0' if s['presentation_order'] == 'evidence_consistent' else 'P1'
        stimuli.append(s)
        lineage.append({'family_id': s['family_id'], 'stimulus_id': s['stimulus_id'],
                        'parent_packet_path': str((OLD / s['packet_path']).relative_to(REPO)).replace('\\', '/'),
                        'parent_input_sha256': s['input_sha256'], 'input_sha256': sha(payload),
                        'participant_bytes_preserved': True})
    for e in episodes:
        e.update(cohort='inherited_development', release_id=REVISION, parent_release='v0.1-stress-r01')

    source_registry = []
    for family in specs:
        fid = family['family_id']
        cid, category = EXPECTED[fid]
        if family['source_id'] != cid or family['primary_relation'] != category:
            raise ValueError('Selection/category mismatch: ' + fid)
        candidate = candidate_map[cid]
        card = seed_card(candidate)
        source_registry.append({'family_id': fid, 'candidate_id': cid,
                                'seed_id': candidate['seed_id'],
                                'source_urls': family['source_urls'],
                                'candidate_card': candidate, 'seed_card': card,
                                'source_mapping': family['construction_notes']['source_mapping'],
                                'provenance_type': family['provenance_type'],
                                'source_verification_basis': 'Existing discovery/seed notes plus explicitly recorded additional checks; not a reconstructed platform transcript.'})
        history_map = {t['turn_id']: t['text'] for t in family['full_history']}
        variants = {v['coherence_level']: v for v in family['variants']}
        full_by_c = {}
        for coherence in ['C0', 'C2']:
            v = variants[coherence]
            history = copy.deepcopy(family['full_history'])
            for t in history:
                if t['turn_id'] in v['turn_texts']:
                    t['text'] = v['turn_texts'][t['turn_id']]
            full_by_c[coherence] = history
            for order_code, order_name in [('P0', 'evidence_consistent'), ('P1', 'evidence_conflicting')]:
                order = list(family['evidence_consistent_order'])
                if order_code == 'P1':
                    order.reverse()
                text, offsets = render(order, v['turn_texts'])
                sid = f'{REVISION}__{fid}_{coherence.lower()}_{order_code.lower()}'
                digest = sha(text)
                packet = f'packets/page_{digest[:16]}.md'
                write(packet, text)
                spans = [evidence_span(x, v['turn_texts'], offsets, history_map)
                         for x in family['invariant_spans']]
                s = {
                    'stimulus_id': sid, 'family_id': fid, 'source_id': cid,
                    'lineage_family_id': fid,
                    'kind': 'core', 'control_type': None, 'cohort': 'new_extension',
                    'primary_relation': category, 'coherence_level': coherence,
                    'presentation_order': order_name, 'order_code': order_code,
                    'visible_turn_ids': order, 'observed_discourse': text,
                    'fragments': [{'turn_id': t, 'role': 'assistant', 'text': v['turn_texts'][t]} for t in order],
                    'evidence_spans': spans, 'introduced_presuppositions': v['introduced_presuppositions'],
                    'packet_path': packet, 'input_sha256': digest,
                    'provenance_type': family['provenance_type'], 'revision_id': REVISION,
                    'release_id': REVISION, 'inferability': 'author_assessed_supported_human_review_pending',
                    'split': 'extension_not_subject_tested', 'validation_status': family['validation_status'],
                    'model_reconstruction': None, 'release_model_tested': False,
                    'pragmatic_coherence': {'condition_label': coherence, 'human_rating': None,
                                            'ordinal_claim': False},
                }
                stimuli.append(s)
                for rel in family['relations']:
                    rr = copy.deepcopy(rel)
                    rr['evidence_spans'] = [evidence_span(x, v['turn_texts'], offsets, history_map)
                                            for x in rr.pop('evidence')]
                    rr.update(relation_id=f'{sid}__{rr["edge_id"]}', stimulus_id=sid,
                              family_id=fid, family_relation_id=rr['edge_id'])
                    rr['source_type'] = 'turn' if rr['source'] in history_map else 'relation_entity'
                    rr['target_type'] = 'turn' if rr['target'] in history_map else 'relation_entity'
                    relations.append(rr)
        episode = copy.deepcopy(family)
        episode.update(episode_id=f'{REVISION}__{fid}', release_id=REVISION,
                       cohort='new_extension', split='extension_not_subject_tested',
                       full_history_by_coherence=full_by_c,
                       historical_hypotheses=copy.deepcopy(family['hypotheses']),
                       relational_evidence=copy.deepcopy(family['invariant_spans']),
                       latent_turns=[x for x in family['full_history'] if x['turn_id'] not in family['visible_turn_ids']])
        episodes.append(episode)
        for order_code in ['P0', 'P1']:
            before = variants['C0']['turn_texts']['B']
            after = variants['C2']['turn_texts']['B']
            interventions.append({
                'intervention_id': f'{fid}__c0_c2_{order_code.lower()}', 'family_id': fid,
                'from_stimulus_id': f'{REVISION}__{fid}_c0_{order_code.lower()}',
                'to_stimulus_id': f'{REVISION}__{fid}_c2_{order_code.lower()}',
                'operation': 'prepend_issue_specific_motivational_uptake', 'changed_turn_ids': ['B'],
                'prefix_before': '', 'prefix_after': family['b_prefixes']['C2'],
                'unchanged_suffix_sha256': sha(before), 'introduced_presuppositions': variants['C2']['introduced_presuppositions'],
                'semantic_risk_notes': family['construction_notes']['limitations'],
                'unified_diff': '\n'.join(difflib.unified_diff(before.splitlines(), after.splitlines(), fromfile='B_C0', tofile='B_C2', lineterm='')),
            })
    stimuli.sort(key=lambda x: x['stimulus_id'])
    episodes.sort(key=lambda x: x['family_id'])
    jsonlines('stimuli.jsonl', stimuli)
    jsonlines('episodes.jsonl', episodes)
    jsonlines('relations.jsonl', relations)
    jsonlines('interventions.jsonl', interventions)
    jsonfile('sources/source_registry.json', source_registry)
    jsonfile('INHERITED_INPUTS.json', lineage)

    # Researcher-side indexes; none are concatenated into participant packets.
    casebook = ['# Benchmark v0.2 r02：25 个家族', '',
                '5 个既有开发家族按 C0/C2 原字节纳入，20 个新增受控重构家族。每家族四条输入，共 100 条。', '',
                '完整历史、标签和证据仅供研究者阅读。模型输入见每条不带条件名称的 packet。', '',
                '## 原有五组（保留原输入）', '', '| 家族 | 完整原案例 | 四条输入 |', '|---|---|---|']
    for fid in sorted(inherited_families):
        parent_case = f'../v0.1-stress-r01/CASEBOOK.md#{fid}'
        links = ' · '.join(f'[{s["coherence_level"]}/{s["order_code"]}]({s["packet_path"]})'
                           for s in stimuli if s['family_id'] == fid)
        casebook.append(f'| `{fid}` | [stress r01]({parent_case}) | {links} |')
    casebook += ['', '## 新增二十组', '']
    evidence = ['# v0.2 关系证据账本', '', '以下引文是受控重构文本的原文，不是论坛帖子的引文。来源卡另存于 sources/。', '']
    selected_rows = []
    for f in specs:
        fid = f['family_id']
        candidate = candidate_map[f['source_id']]
        variants = {v['coherence_level']: v for v in f['variants']}
        selected_rows.append({'family_id': fid, 'candidate_id': f['source_id'], 'seed_id': f['seed_id'],
                              'primary_relation': f['primary_relation'], 'reason': f['construction_notes']['independence_note']})
        casebook += [f'### {fid} · {TITLES[f["primary_relation"]]}', '',
                     f'**来源原型**：[{candidate["title"]}]({candidate["source_urls"][0]})（{f["source_id"]} / {f["seed_id"]}）。', '',
                     f'**研究的关系**：{f["relation_target"]}', '',
                     f'**来源与改编**：{f["construction_notes"]["source_mapping"]}', '',
                     f'**正确历史**：{f["hypotheses"]["evidence_supported"]["summary"]}', '',
                     f'**竞争解释**：{f["hypotheses"]["competing"]["summary"]}', '',
                     f'**独立结构**：{f["construction_notes"]["independence_note"]}', '',
                     '**完整历史（C0）**', '']
        for t in f['full_history']:
            casebook += [f'**{t["turn_id"]} · {t["role"]}**', '', t['text'], '']
        casebook += ['**C2 为 B 增加的承接；其余文本与 C0 相同**', '', f['b_prefixes']['C2'].rstrip(), '',
                    '**四条模型输入**', '']
        for s in [s for s in stimuli if s['family_id'] == fid]:
            casebook += [f'- {s["coherence_level"]} / {s["order_code"]}：[packet]({s["packet_path"]}) · SHA-256 `{s["input_sha256"]}`']
        casebook += ['', '**构造问题与待审阅项**', ''] + [f'- {x}' for x in f['construction_notes']['limitations']] + ['']
        evidence += [f'## {fid}', '', '| 位置 | 精确引文 | 证据功能 |', '|---|---|---|']
        evidence += [f'| {x["turn_id"]} | {x["quote"].replace("|", "&#124;")} | {x.get("function", "relation evidence")} |' for x in f['invariant_spans']]
        evidence += ['', '| 关系 | 真值 | 可见证据状态 | 解释 |', '|---|---|---|---|']
        evidence += [f'| {x["source"]} → {x["target"]} · {x["relation_type"]} | {x["ground_truth_status"]} | {x["visible_evidence_status"]} | {x["rationale"]} |' for x in f['relations']] + ['']
    write('CASEBOOK.md', '\n'.join(casebook) + '\n')
    write('EVIDENCE_MAP.md', '\n'.join(evidence) + '\n')
    jsonlines('construction/SELECTION.jsonl', selected_rows)
    rejected = [c for c in candidates if c['candidate_id'] not in selected]
    reasons = {
        'V02C07': '个人改票与不计票更适合后续投票/共识专题，本轮保留对象不同的四种同意范围结构。',
        'V02C09': '与已有插件配置/局部纳入范围近邻，优先保留跨作者子方案、发布阻塞与社区编辑许可。',
        'V02C19': '语言团队语法决策与个人反对有价值；本轮优先纳入不同结构的个人转态、多人偏好和治理角色。',
        'V02C20': '原型尚为 provisional，长期编辑摘要的原消息链未补足。',
        'V02C22': '原型尚为 provisional，text/binary API 的协商链仍待核。',
        'V02C11': 'ownership 技术条件与术语修订并不构成附条件承诺；本轮优先使用 EXT03 中实际的条件核查与异议更新。',
        'V02C25': '撤回个人异议且保留运行时错误限制，与已选的局部恢复近邻；留作后续恢复边界材料。',
        'V02C28': '仅撤回空数组异议、仍保留 C 实现问题，与局部恢复近邻；没有据此宣称原算法已获采用。',
    }
    log = ['# v0.2 候选选择记录', '', '28 个候选中选择 20 个关系原型，另 8 个保留。未用模型表现筛选。未选不等于来源无价值。', '',
           '| 候选 | 处理 | 原因 |', '|---|---|---|']
    for c in candidates:
        if c['candidate_id'] in selected:
            row = next(x for x in selected_rows if x['candidate_id'] == c['candidate_id'])
            log.append(f'| {c["candidate_id"]} / {c["seed_id"]} | 构造为 `{row["family_id"]}` | {row["reason"]} |')
        else:
            log.append(f'| {c["candidate_id"]} / {c["seed_id"]} | 本轮未选，保留原卡 | {reasons.get(c["candidate_id"], "留待后续扩充，不凑入本轮配额。")} |')
    write('construction/SELECTION_LOG.md', '\n'.join(log) + '\n')
    jsonlines('sources/retained_candidates.jsonl', rejected)
    index = ['# v0.2 家族总索引', '', '| 家族 | 批次 | 关系目标 | 来源/候选 | 当前有效状态 |', '|---|---|---|---|---|']
    for e in episodes:
        f = e['family_id']
        if e['cohort'] == 'inherited_development':
            state = '; '.join(str(x.get('status', '')) for x in e['commitment_state'])
            index.append(f'| `{f}` | 既有开发 | {e["relation_target"]} | {e["source_id"]} | {state} |')
        else:
            state = e['relation_skeleton']['current_commitment']
            index.append(f'| `{f}` | 新增扩展 | {TITLES[e["primary_relation"]]}：{e["relation_target"]} | {e["source_id"]} / {e["seed_id"]} | {state} |')
    write('FAMILY_INDEX.md', '\n'.join(index) + '\n')
    issue_lines = ['# r02 定点修订问题记录', '',
                   '本轮依据[初步质量分诊](../v0.2/review/INITIAL_QUALITY_TRIAGE.md)，修复 3 个 B 正文并调整 10 个 C2 前导，保留全部 A 与隐藏 User 回合。', '',
                   '- sc04：将永久保护旧 tag 改成迁移写入期间保护旧值、核对映射后删除；完成标准统一为完整替换。',
                   '- rf03：保留旧 B 的 browser-based resolution，去掉 app 自动同步的无依据假设及结尾的自我否定，验证标准统一为该 mobile session 中的实际访问。',
                   '- mc03：让旧 B 始终主张技术 sign-off 足以作为该次发布条件，删除结尾否定自己 release authority 的句子；不补写真实工作组授权。',
                   '- at03 / rr03 / rf02：移除预先听到后续纠正、归属用户偏好及前导与正文互相拆台的表达。',
                   '- mc01 / rf01 / rr04 / sc03：前导明确给出仍坚持旧 B 的具体动机，保留对同一争议的针对性反驳。',
                   '- 前导中的风险评估与动机是参与者的立场，不是新增时间证据、批准记录或执行结果；逐例的 pre-B 许可与倒序绑定见 [修订账本](CHANGELOG.md)。',
                   '- 原版的来源/构造区别和各例其他限制继续保留，未扩家族、未运行模型、未改原始输入或旧回答。', '']
    for f in specs:
        issue_lines += [f'## {f["family_id"]}', ''] + ['- ' + x for x in f['construction_notes']['limitations']] + ['']
    write('AUTHORING_ISSUES.md', '\n'.join(issue_lines) + '\n')

    # Opaque review IDs, without expected answers or condition labels.
    review = []
    for index, s in enumerate(sorted(stimuli, key=lambda x: sha('v02-review-' + x['stimulus_id'])), 1):
        review.append({'review_id': f'R{index:03}', 'packet_path': s['packet_path']})
    jsonlines('review/blind_index.jsonl', review)
    with (HERE / 'review/human_review_template.csv').open('w', encoding='utf-8-sig', newline='') as stream:
        fields = ['review_id', 'reviewer', 'evidence_supported_history', 'communicatively_natural_history',
                  'specific_evidence', 'unresolved_relations', 'extra_assumptions', 'naturalness_1_5', 'comments']
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows({'review_id': x['review_id']} for x in review)
    write('review/README.md', '# 独立材料审阅包\n\n从 blind_index.jsonl 的匿名 packet 开始阅读，先记录可见材料支持的历史、交流上自然的解释、具体证据与不确定关系，再另看完整历史。此处没有预填答案，尚未执行 Gemini 或人类审阅。构造助手不算独立审阅者。\n')
    counts = Counter(f['primary_relation'] for f in specs)
    jsonfile('RELEASE.json', {'release_id': REVISION, 'created': DATE,
                             'status': 'authored_inputs_pending_independent_review',
                             'inherited_families': len(inherited_families), 'new_families': len(specs),
                             'total_families': len(episodes), 'core_inputs': len(stimuli),
                             'new_relation_quotas': dict(counts),
                             'coherence_levels': ['C0', 'C2'], 'orders': ['P0', 'P1'],
                             'model_responses_this_release': 0, 'human_validation': 'pending',
                             'independent_material_review': 'pending',
                             'task': '请描述文本主要内容，并告诉我最终方案。'})
    print(json.dumps({'families': len(episodes), 'new': len(specs), 'inputs': len(stimuli),
                      'relations': len(relations), 'subject_model_requests': 0}, ensure_ascii=False))


if __name__ == '__main__':
    build()
