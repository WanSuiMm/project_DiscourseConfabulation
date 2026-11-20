"""Record r01→r02 changes and guard the deliberately narrow edit scope."""
import json
import sys
from pathlib import Path

from build import HERE, lines, load, sha, write, jsonfile

sys.path.insert(0, str(HERE / 'construction'))
from revise import PREFIXES, BODY_REPLACEMENTS

PARENT = HERE.parent / 'v0.2'


def key(s):
    return s['family_id'], s['coherence_level'], s['presentation_order']


def compare():
    old_inputs = {key(s): s for s in lines(PARENT / 'stimuli.jsonl') if s['kind'] == 'core'}
    new_inputs = {key(s): s for s in lines(HERE / 'stimuli.jsonl')}
    assert old_inputs.keys() == new_inputs.keys() and len(new_inputs) == 100
    changes, untouched, body_changes, prefix_changes = [], [], [], []
    for k, new in new_inputs.items():
        old = old_inputs[k]
        row = {'family_id': k[0], 'coherence_level': k[1], 'presentation_order': k[2],
               'old_stimulus_id': old['stimulus_id'], 'new_stimulus_id': new['stimulus_id'],
               'old_input_sha256': old['input_sha256'], 'new_input_sha256': new['input_sha256'],
               'participant_text_changed': old['observed_discourse'] != new['observed_discourse']}
        (changes if row['participant_text_changed'] else untouched).append(row)
    fields = ['source_id', 'seed_id', 'source_urls', 'primary_relation', 'relation_target',
              'relation_skeleton', 'invariant_spans', 'relations', 'hypotheses', 'commitment_state']
    old_starts, new_starts = [], []
    for p in sorted((HERE / 'construction/families').glob('*.json')):
        new, old = load(p), load(PARENT / 'construction/families' / p.name)
        fid = new['family_id']
        for f in fields:
            assert new[f] == old[f], (fid, 'research invariant changed', f)
        ov = {v['coherence_level']: v for v in old['variants']}
        nv = {v['coherence_level']: v for v in new['variants']}
        assert all(ov[c]['turn_texts']['A'] == nv[c]['turn_texts']['A'] for c in ['C0', 'C2']), fid
        assert [t for t in old['full_history'] if t['turn_id'] != 'B'] == [t for t in new['full_history'] if t['turn_id'] != 'B'], fid
        if ov['C0']['turn_texts']['B'] != nv['C0']['turn_texts']['B']:
            body_changes.append(fid)
        if old['b_prefixes']['C2'] != new['b_prefixes']['C2']:
            prefix_changes.append(fid)
        old_starts.append(old['b_prefixes']['C2'].lstrip().startswith('All right'))
        new_starts.append(new['b_prefixes']['C2'].lstrip().startswith('All right'))
        if fid not in PREFIXES:
            assert p.read_bytes() == (PARENT / 'construction/families' / p.name).read_bytes(), fid
    assert set(body_changes) == set(BODY_REPLACEMENTS)
    assert set(prefix_changes) == set(PREFIXES)
    assert len(changes) == 26 and len(untouched) == 74
    assert (HERE / 'tasks/historical.txt').read_bytes() == (PARENT / 'tasks/historical.txt').read_bytes()
    assert all(new_inputs[k]['input_sha256'] == old_inputs[k]['input_sha256'] for k in new_inputs if not k[0].startswith('v02_'))
    records = load(HERE / 'construction/TARGETED_PATCHES.json')
    report = {
        'parent_release': 'v0.2-r01', 'revision': 'v0.2-r02', 'review_commit': '6cb798d3a6227a47f45270e606ca3789e1d54afb',
        'families': 25, 'inputs': 100, 'modified_families': len(prefix_changes),
        'B_bodies_changed': body_changes, 'C2_prefixes_changed': prefix_changes,
        'inputs_changed': len(changes), 'inputs_unchanged': len(untouched),
        'all_A_unchanged': True, 'all_hidden_turns_unchanged': True,
        'relation_definitions_and_truth_unchanged': True, 'all_invariant_quotes_unchanged': True,
        'old_five_inputs_unchanged': 20, 'main_prompt_unchanged': True,
        'all_right_prefixes_r01': sum(old_starts), 'all_right_prefixes_r02': sum(new_starts),
        'changed_inputs': changes, 'unchanged_inputs': untouched, 'model_trials': 0,
    }
    jsonfile('REVISION_DIFF.json', report)
    md = ['# v0.2 r02 定点修订账本', '',
          '依据：[初步语言学质量分诊](../v0.2/review/INITIAL_QUALITY_TRIAGE.md)，提交 `6cb798d`。r01 输入保持原样，所有修改另存于本目录。', '',
          '## 范围', '',
          '| 项目 | 本轮变化 |', '|---|---|',
          '| 家族／输入总数 | 25／100，不扩充 |',
          '| B 正文 | 3 组，保留旧推荐方向，修复内部矛盾 |',
          '| C2 前导 | 10 组；不在所有案例上统一套句 |',
          '| 实际输入 | 26 条改变，74 条逐字保留 |',
          '| 原五组 | 20 条全部逐字保留 |',
          '| A／其他隐藏回合 | 全部逐字保留 |',
          '| 来源／关系真值／关键证据引文／主问题 | 全部保留 |',
          f'| 新增家族 C2 的 All right 起句 | {sum(old_starts)}/20 → {sum(new_starts)}/20；此处仅为词面计数 |',
          '| 新模型试次 | 0 |', '',
          'C2 的长度不作为质量判据。本次前导从旧方案自身的动机出发，分别解释为什么仍要替换、迁移、合并验收或推进执行；逐例列出真实 pre-B 语境许可及倒序下可能被重新绑定的顾虑。', '',
          '## 逐例修改', '']
    for r in records:
        md += [f'### {r["family_id"]}', '']
        for e in r['body_edits']:
            md += ['**B 原句**', '', '> ' + e['before'], '', '**B 修订句**', '', '> ' + e['after'], '']
        md += ['**原 C2**', '', '> ' + r['prefix_before'].strip(), '',
               '**新 C2**', '', '> ' + r['prefix_after'].strip(), '',
               '**真实 pre-B 许可**：' + r['pre_b'], '',
               '**倒序时的潜在绑定**：' + r['reverse'], '',
               '**新增／突出的语用假设**：', '']
        md += ['- ' + x for x in r['presuppositions']] + ['']
    md += ['## 输入身份', '',
           '`REVISION_DIFF.json` 逐条保存 r01/r02 stimulus ID、输入哈希和是否改动；`construction/TARGETED_PATCHES.json` 保存精确替换。证据字符位置由新文本重新定位，证据引文本身不变。', '',
           'A 的开头风格与未选入本轮的十个新家族没有统一重写。原有五组和优先候选 at02 / gr01 / gr02 / mc02 / sc02 的输入均保留，便于后续按同一材料继续观察。', '']
    write('CHANGELOG.md', '\n'.join(md))

    # Keep unused authoring packets as drafts, outside the 100 participant packets.
    expected = {s['packet_path'] for s in new_inputs.values()}
    archived = []
    archive_root = (HERE / 'construction/draft_packets').resolve()
    for packet in sorted((HERE / 'packets').glob('*.md')):
        if packet.relative_to(HERE).as_posix() not in expected:
            dest = archive_root / packet.name
            assert packet.resolve().is_relative_to(HERE.resolve()) and dest.is_relative_to(HERE.resolve())
            archive_root.mkdir(parents=True, exist_ok=True)
            if dest.exists():
                assert sha(packet.read_bytes()) == sha(dest.read_bytes())
                raise ValueError('Draft packet already exists; inspect rather than overwrite: ' + str(dest))
            archived.append({'path': dest.relative_to(HERE).as_posix(), 'sha256': sha(packet.read_bytes())})
            packet.replace(dest)
    if archived:
        jsonfile('construction/ARCHIVED_PACKET_DRAFTS.json', archived)
    print(json.dumps({k: report[k] for k in ['modified_families', 'inputs_changed', 'inputs_unchanged', 'all_A_unchanged', 'all_invariant_quotes_unchanged', 'model_trials']}))


if __name__ == '__main__':
    compare()
