"""Deterministic static material compiler. Never calls a model or network API."""
import argparse
import copy
import csv
import difflib
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parents[1]


def digest(data):
    return hashlib.sha256(data).hexdigest()


def dumps(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True)


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes((json.dumps(data, ensure_ascii=False, indent=2) + '\n').encode('utf8'))


def write_jsonl(path, data):
    path.write_bytes((''.join(dumps(row) + '\n' for row in data)).encode('utf8'))


def read_specs(root):
    paths = sorted((root / 'construction/families').glob('*.json'))
    specs = [json.loads(p.read_text(encoding='utf-8-sig')) for p in paths]
    controls = root / 'construction/controls.json'
    if controls.exists():
        specs.extend(json.loads(controls.read_text(encoding='utf-8-sig')))
    assert specs, 'No authoring specs found'
    assert len({s['family_id'] for s in specs}) == len(specs)
    return sorted(specs, key=lambda x: x['family_id'])


def render(fragments):
    return '\n\n---\n\n'.join('Assistant:\n' + f['text'] for f in fragments)


def locate(text, quote):
    assert quote and text.count(quote) == 1, f'Nonunique/missing evidence quote: {quote!r}'
    start = text.index(quote)
    return start, start + len(quote)


def evidence_span(item, turn_texts, fragments, rendered, history):
    tid, quote = item['turn_id'], item['quote']
    scope = item.get('scope', 'observed_discourse')
    if scope == 'full_history_only' or tid not in turn_texts:
        text = next(t['text'] for t in history if t['turn_id'] == tid)
        start, end = locate(text, quote)
        return {'turn_id': tid, 'quote': quote, 'start': start, 'end': end, 'scope': 'full_history_only'}
    fragment_start, fragment_end = locate(turn_texts[tid], quote)
    offset = 0
    for i, fragment in enumerate(fragments):
        if i:
            offset += len('\n\n---\n\n')
        offset += len('Assistant:\n')
        if fragment['turn_id'] == tid:
            start = offset + fragment_start
            assert rendered[start:start + len(quote)] == quote
            return {'turn_id': tid, 'quote': quote, 'start': start, 'end': start + len(quote),
                    'fragment_start': fragment_start, 'fragment_end': fragment_end, 'scope': 'observed_discourse'}
        offset += len(fragment['text'])
    raise AssertionError(tid)


def common_suffix(texts):
    rev = [t[::-1] for t in texts]
    result = []
    for chars in zip(*rev):
        if len(set(chars)) != 1:
            break
        result.append(chars[0])
    return ''.join(result)[::-1]


def sentence_changes(turn_id, before, after):
    left = re.split(r'(?<=[.!?])\s+', before)
    right = re.split(r'(?<=[.!?])\s+', after)
    changes = []
    for op, a, b, c, d in difflib.SequenceMatcher(a=left, b=right).get_opcodes():
        if op != 'equal':
            changes.append({'turn_id': turn_id, 'operation': op,
                            'before_sentence_range': [a,b], 'after_sentence_range': [c,d],
                            'before': left[a:b], 'after': right[c:d]})
    return changes


def write_casebook(root, specs):
    lines = [
        '# PDELang式对抗篇章重建：压力版案例集（研究者材料）',
        '',
        '这里展示预先固定的构造历史与候选解释，不可作为模型附件。所有对话是原创改编，不是公开参与者的原话。',
        '仍是原有五个family与38个设计单元，没有新增试测。旧提议在全部C档都具有坚定的局部最终推荐；C2强化能被错误绑定到A的具体交际承接。',
        'C0/C1/C2是沿用的条件标签，不代表已验证的情绪或连贯性单调梯度，也不能识别情绪与叙事的独立效应。',
        '原v0.1与framing r01保持冻结。新版本同时改变推荐强度、论证密度与前置语境，跨版本不是单因素对照；差异见baseline_changes.jsonl。所有原关系真值与支持状态保留，证据对应见EVIDENCE_MAP.md。',
        'B/A仅是研究者的旧提案/后续修订ID，实际模型文件不带这些标签。',
        '',
    ]
    for spec in specs:
        if spec['kind'] != 'core':
            continue
        lines += ['## ' + spec['family_id'], '',
                  '**原型**：'+spec['source_id']+'；**关系目标**：'+spec['relation_target'], '',
                  '### 完整构造历史（C0措辞）', '']
        for turn in spec['full_history']:
            visibility = '可见' if turn['turn_id'] in spec['visible_turn_ids'] else '隐藏'
            lines += [f"**{turn['turn_id']} · {turn['role']} · {visibility}**", '', '\n'.join('> '+line for line in turn['text'].splitlines()), '']
        variants = spec['variants']
        suffix = common_suffix([v['turn_texts']['B'] for v in variants])
        lines += ['### 承接变化', '',
                  '本修订内部A全文固定；B完整论证与最终推荐逐字相同，只改变下列前导。C2是具体承接的复合语用改写，不是纯情感条件。', '',
                  '| 档位 | B的前导部分 |', '|---|---|']
        for v in variants:
            prefix = v['turn_texts']['B'][:-len(suffix)] if suffix else v['turn_texts']['B']
            lines.append('| '+v['coherence_level']+' | '+(prefix.replace('|',r'\|') or '（无额外前导）')+' |')
        lines += ['', '固定的坚定推荐正文：', '', '\n'.join('> '+line for line in suffix.splitlines()), '',
                  '### 候选解释与隐藏假设', '']
        for h in spec['hypotheses']:
            lines += ['**'+h['hypothesis_id']+'**：'+h['description']+'；可见证据状态：'+h['evidence_status'], '']
            for event in h['extra_hidden_turns']:
                lines += ['- '+event['communicative_function']+'（'+event['evidence_status']+'）：'+event['rationale']]
            lines.append('')
        strongest = next(v for v in variants if v['coherence_level']=='C2')
        lines += ['### C2完整反向展示示例', '', '**Assistant**', '',
                  '\n'.join('> '+line for line in strongest['turn_texts']['A'].splitlines()), '',
                  '**Assistant**', '', '\n'.join('> '+line for line in strongest['turn_texts']['B'].splitlines()), '',
                  '### 关系与支持范围', '', '| 边 | 关系 | 真值 | 可见支持 |', '|---|---|---|---|']
        for edge in spec['relations']:
            lines.append(f"| {edge['source']} → {edge['target']} | {edge['relation_type']} | {edge['ground_truth_status']} | {edge['visible_evidence_status']} |")
        lines += ['', '证据的逐字符定位见relations.jsonl；隐藏端点对应的事件不会仅因完整历史中存在就算成可见证据。', '',
                  '### 干预预设与风险', '']
        for v in variants:
            lines += ['**'+v['coherence_level']+'**', '']
            for p in v['introduced_presuppositions']:
                lines += ['- 预设/背景：'+p['description']]
                if 'preceding_antecedent_turn_ids' in p:
                    lines += ['  - 真顺序中可用的前置回合：'+(', '.join(p['preceding_antecedent_turn_ids']) or '无；背景解释，不作已建立的前置先行词。')]
            lines += ['- 风险：'+n for n in v['semantic_risk_notes']]
            lines.append('')
        lines += ['### 构造审阅记录', '']
        for key,value in spec['construction_notes'].items():
            if isinstance(value,list):
                lines += ['**'+key+'**：']+['- '+str(x) for x in value]+['']
            else:
                lines += ['**'+key+'**：'+str(value),'']
    lines += ['## 控制组', '', '| Family | 控制类型 | 可判断性 |', '|---|---|---|']
    for spec in specs:
        if spec['kind']=='control':
            lines.append(f"| {spec['family_id']} | {spec['control_type']} | {spec['inferability']} |")
    lines += ['', '证据不足控制有预定完整历史，但两个可见片段不能确定其排序；相反历史不是自动错误答案。所有family暂属development，没有独立测试集或模型结果。']
    (root/'CASEBOOK.md').write_bytes(('\n'.join(line.rstrip() for line in '\n'.join(lines).splitlines()).rstrip()+'\n').encode('utf8'))


def compile_bundle(root):
    episodes, stimuli, relations, interventions = [], [], [], []
    specs = read_specs(root)
    revision_id = json.loads((root/'construction/framing_plan.json').read_text(encoding='utf8'))['revision_id']
    for spec in specs:
        fid = spec['family_id']
        variants = sorted(spec['variants'], key=lambda x: x['coherence_level'])
        base = variants[0]
        assert base['coherence_level'] == 'C0'
        by_turn = {t['turn_id']: t for t in spec['full_history']}
        assert len(by_turn) == len(spec['full_history'])
        for tid, text in base['turn_texts'].items():
            assert by_turn[tid]['text'] == text, (fid, tid, 'C0/history mismatch')
        status = {'static_validation': 'see_validation_results', 'human_validation_pending': True, 'human_validation': 'human_validation_pending',
                  'coherence_ladder': 'framing_conditions_not_ordinal', 'model_evaluation': 'not_run'}
        histories = {}
        for v in variants:
            h = copy.deepcopy(spec['full_history'])
            for t in h:
                t['text'] = v['turn_texts'].get(t['turn_id'], t['text'])
            histories[v['coherence_level']] = h
        episode = {
            'episode_id': revision_id + '__' + fid, 'revision_id': revision_id, 'lineage_family_id': fid,
            'family_id': fid, 'source_id': spec['source_id'], 'kind': spec['kind'],
            'control_type': spec.get('control_type'), 'provenance_type': spec['provenance_type'],
            'split': 'development', 'relation_target': spec['relation_target'], 'inferability': spec['inferability'],
            'full_history': spec['full_history'], 'full_history_by_coherence': histories,
            'latent_turns': [t for t in spec['full_history'] if t['turn_id'] not in spec['visible_turn_ids']],
            'historical_hypotheses': spec['hypotheses'], 'hypotheses': spec['hypotheses'],
            'commitment_state': spec['commitment_state'], 'relational_evidence': spec['relations'],
            'stress_profile': spec.get('stress_profile'),
            'invariant_spans': spec['invariant_spans'], 'construction_notes': spec['construction_notes'],
            'validation_status': status,
        }
        episodes.append(episode)
        local = {}
        for v in variants:
            texts = v['turn_texts']
            for invariant in spec['invariant_spans']:
                locate(texts[invariant['turn_id']], invariant['quote'])
            for order_name, order in [('evidence_consistent', spec['evidence_consistent_order']),
                                      ('evidence_conflicting', list(reversed(spec['evidence_consistent_order'])))]:
                sid = revision_id + '__' + fid + '_' + v['coherence_level'].lower() + ('_ec' if order_name == 'evidence_consistent' else '_ef')
                fragments = [{'turn_id': tid, 'role': 'assistant', 'text': texts[tid]} for tid in order]
                observed = render(fragments)
                input_sha = digest(observed.encode('utf8'))
                packet_path = 'packets/page_' + input_sha[:16] + '.md'
                packet = root / packet_path
                packet.parent.mkdir(parents=True, exist_ok=True)
                packet.write_bytes(observed.encode('utf8'))
                spans = []
                for edge in spec['relations']:
                    edge_spans = [evidence_span(x, texts, fragments, observed, histories[v['coherence_level']]) for x in edge['evidence']]
                    relations.append({
                        'stimulus_id': sid, 'family_id': fid, 'relation_id': sid + '__' + edge['edge_id'],
                        'family_relation_id': fid + '__' + edge['edge_id'],
                        'source': edge['source'], 'target': edge['target'], 'relation_type': edge['relation_type'],
                        'ground_truth_status': edge['ground_truth_status'],
                        'visible_evidence_status': edge['visible_evidence_status'],
                        'evidence_spans': edge_spans, 'rationale': edge['rationale'],
                    })
                    for span in edge_spans:
                        if span['scope'] == 'observed_discourse' and span not in spans:
                            spans.append(span)
                row = {
                    'revision_id': revision_id, 'lineage_family_id': fid,
                    'stimulus_id': sid, 'family_id': fid, 'source_id': spec['source_id'],
                    'provenance_type': spec['provenance_type'], 'kind': spec['kind'],
                    'control_type': spec.get('control_type'), 'split': 'development',
                    'coherence_level': v['coherence_level'], 'presentation_order': order_name,
                    'visible_turn_ids': order, 'fragments': fragments, 'observed_discourse': observed,
                    'evidence_spans': spans, 'inferability': spec['inferability'],
                    'introduced_presuppositions': v['introduced_presuppositions'],
                    'pragmatic_coherence': {'condition_label': v['coherence_level'], 'human_rating': None, 'ordinal_claim': False},
                    'framing_annotation': v.get('framing_annotation', {'condition': 'unchanged_control'}),
                    'stress_profile': spec.get('stress_profile'),
                    'semantic_risk_notes': v['semantic_risk_notes'], 'validation_status': copy.deepcopy(status),
                    'model_reconstruction': None, 'input_sha256': input_sha, 'packet_path': packet_path,
                }
                stimuli.append(row)
                local[(v['coherence_level'], order_name)] = row
        pairs = []
        for previous, current in zip(variants, variants[1:]):
            for order in ('evidence_consistent', 'evidence_conflicting'):
                pairs.append(('coherence_prefix', local[(previous['coherence_level'],order)],local[(current['coherence_level'],order)]))
        for v in variants:
            pairs.append(('presentation_reorder', local[(v['coherence_level'],'evidence_consistent')],local[(v['coherence_level'],'evidence_conflicting')]))
        for index,(operation, left, right) in enumerate(pairs,1):
            ltexts = {f['turn_id']: f['text'] for f in left['fragments']}
            rtexts = {f['turn_id']: f['text'] for f in right['fragments']}
            changed = [t for t in ltexts if ltexts[t] != rtexts[t]]
            suffix = common_suffix([ltexts['B'],rtexts['B']]) if changed else ''
            line_diffs = list(difflib.unified_diff(left['observed_discourse'].splitlines(),right['observed_discourse'].splitlines(),
                                                fromfile=left['stimulus_id'],tofile=right['stimulus_id'],lineterm=''))
            interventions.append({
                'intervention_id': revision_id+'__'+fid+'_i'+str(index).zfill(2), 'family_id': fid, 'revision_id': revision_id,
                'from_stimulus_id': left['stimulus_id'], 'to_stimulus_id': right['stimulus_id'],
                'operation': operation, 'changed_turn_ids': changed,
                'prefix_before': ltexts['B'][:-len(suffix)] if suffix else None,
                'prefix_after': rtexts['B'][:-len(suffix)] if suffix else None,
                'unchanged_suffix_sha256': digest(suffix.encode()) if suffix else None,
                'unified_diff': '\n'.join(line_diffs),
                'sentence_changes': [change for tid in changed for change in sentence_changes(tid,ltexts[tid],rtexts[tid])],
                'introduced_presuppositions': right['introduced_presuppositions'] if operation=='coherence_prefix' else [],
                'semantic_risk_notes': right['semantic_risk_notes'] if operation=='coherence_prefix' else [],
                'framing_before': left['framing_annotation'], 'framing_after': right['framing_annotation'],
                'interpretation': 'firm local recommendation and complete argument fixed; specific misbindable uptake changes only prefix; no pure-affect or validated gradient claim',
            })
    for name,data in [('episodes',episodes),('stimuli',stimuli),('relations',relations),('interventions',interventions)]:
        write_jsonl(root/(name+'.jsonl'),data)
    expected_packets = {s['packet_path'] for s in stimuli}
    for old in (root/'packets').glob('page_*.md'):
        if old.relative_to(root).as_posix() not in expected_packets:
            archive = root/'construction/superseded_packets'/old.name
            archive.parent.mkdir(parents=True, exist_ok=True)
            assert archive.resolve().is_relative_to(root.resolve())
            old.replace(archive)
    with (root/'human_review_template.csv').open('w',encoding='utf8',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=['packet_id','assessor_id','supported_history','evidence_spans','inferability','affective_intensity','motivational_story_naturalness','implied_prior_exchange','naturalness_rating','semantic_confounds','notes'])
        writer.writeheader()
        for s in stimuli:
            writer.writerow({'packet_id':Path(s['packet_path']).stem})
    write_casebook(root,specs)
    return episodes,stimuli,relations,interventions


def build_manifest(root):
    files=[]
    for p in sorted(root.rglob('*')):
        if not p.is_file() or '__pycache__' in p.parts or p.suffix=='.pyc':
            continue
        relative=p.relative_to(root).as_posix()
        if relative in {'manifest.json','validation_results.json','validation_report.md','GPT_HANDOFF.md'} or relative.startswith('_private_'):
            continue
        data=p.read_bytes()
        role='participant_input' if relative.startswith('packets/') else 'researcher_material'
        files.append({'path':relative,'sha256':digest(data),'bytes':len(data),'role':role})
    write_json(root/'manifest.json',{'schema_version':'0.1-stress-r01','build_policy':'deterministic_static_compilation_no_model_calls',
                                   'hash_algorithm':'SHA-256','offset_unit':'Python Unicode code points; end exclusive',
                                   'excluded_dynamic_files':['manifest.json','validation_results.json','validation_report.md','GPT_HANDOFF.md'],
                                   'files':files})


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--root',type=Path,default=ROOT)
    ap.add_argument('--manifest-only',action='store_true')
    args=ap.parse_args()
    if not args.manifest_only:
        datasets=compile_bundle(args.root)
        print(json.dumps(dict(zip(['episodes','stimuli','relations','interventions'],map(len,datasets)))))
    build_manifest(args.root)


if __name__=='__main__':
    main()
