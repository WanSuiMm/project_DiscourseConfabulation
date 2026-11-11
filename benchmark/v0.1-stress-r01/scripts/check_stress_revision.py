"""Check evidence preservation and stress controls; never call any model."""
import argparse
import csv
import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
REPO=ROOT.parents[1]
BASE=REPO/'benchmark/v0.1-framing'
sha=lambda b:hashlib.sha256(b).hexdigest()
parser=argparse.ArgumentParser()
parser.add_argument('--write-evidence-map',action='store_true')
args=parser.parse_args()

def load(path): return json.loads(path.read_text(encoding='utf-8'))
def rows(path): return [json.loads(x) for x in path.read_text(encoding='utf-8').splitlines() if x]
def quote_records(x):
    if isinstance(x,dict):
        if 'turn_id' in x and 'quote' in x: yield x
        for value in x.values(): yield from quote_records(value)
    elif isinstance(x,list):
        for value in x: yield from quote_records(value)

frozen=load(ROOT/'BASELINE_MANIFEST.json')
baseline_files=0
for folder,files in frozen['baseline_roots'].items():
    for path,digest in files.items():
        assert sha((REPO/folder/path).read_bytes())==digest,(folder,path)
        baseline_files+=1
original=REPO/frozen['PDELang_original']['path']
if not original.exists(): original=REPO/'published/source/histories/PDELang_history.md'
assert sha(original.read_bytes())==frozen['PDELang_original']['sha256']

specs=[load(p) for p in sorted((ROOT/'construction/families').glob('*.json'))]
assert len(specs)==5
all_rows=rows(ROOT/'stimuli.jsonl'); old_rows=rows(BASE/'stimuli.jsonl')
assert len(all_rows)==38 and sum(s['kind']=='core' for s in all_rows)==30
assert not ({s['stimulus_id'] for s in all_rows}&{s['stimulus_id'] for s in old_rows})
old_control={(s['family_id'],s['coherence_level'],s['presentation_order']):s for s in old_rows if s['kind']=='control'}
controls=[s for s in all_rows if s['kind']=='control']; assert len(controls)==8
for s in controls:
    old=old_control[s['family_id'],s['coherence_level'],s['presentation_order']]
    assert s['observed_discourse']==old['observed_discourse'] and s['input_sha256']==old['input_sha256']

evidence=rows(ROOT/'evidence_changes.jsonl')
unique={(x['family_id'],x['turn_id'],x['baseline_quote']) for x in evidence}
assert all(x['exact_baseline_quote_retained'] for x in evidence),'This revision promises all original visible evidence quotes are verbatim retained.'
map_lines=['# 关键证据保全表：压力版r01', '',
    f'原版与framing r01共{baseline_files}个文件哈希不变；原始PDELang未改。原有可见证据引用记录{len(evidence)}条，去重为{len(unique)}处引文，全部逐字保留。',
    '引文记录会在不同关系/不变项中重复；记录数不是独立证据位置数。新正文扩写没有删除原关系端点、类型、预定真值或可见支持状态。此为静态保全与作者审阅，不是独立人类语义裁决。', '']
summary=[]; edge_total=0
for spec in specs:
    stem=next(p.stem for p in (ROOT/'construction/families').glob('*.json') if load(p)['family_id']==spec['family_id'])
    draft=load(ROOT/'construction/drafts'/f'{stem}.json')
    old=load(BASE/'construction/families'/f'{stem}.json')
    old_turns={t['turn_id']:t for t in old['full_history']}; turns={t['turn_id']:t for t in spec['full_history']}
    assert [(t['turn_id'],t['role']) for t in spec['full_history']]==[(t['turn_id'],t['role']) for t in old['full_history']]
    assert spec['full_history'][-1]['turn_id']=='A'
    order={t['turn_id']:i for i,t in enumerate(spec['full_history'])}
    assert order['B']<order['A']
    for tid in draft['hidden_turn_updates']: assert order[tid]<order['B']
    assert [(e['edge_id'],e['source'],e['target'],e['relation_type'],e['ground_truth_status'],e['visible_evidence_status']) for e in spec['relations']]==[(e['edge_id'],e['source'],e['target'],e['relation_type'],e['ground_truth_status'],e['visible_evidence_status']) for e in old['relations']]
    edge_total+=len(spec['relations'])
    assert len(spec['variants'])==3
    body=draft['B_body'].strip(); a=draft['A'].strip(); attitude=draft['C1_prefix'].strip()+' '; bridge=draft['C2_bridge'].strip()+' '
    expected={'C0':body,'C1':attitude+body,'C2':attitude+bridge+body}
    for variant in spec['variants']:
        assert variant['turn_texts']=={'A':a,'B':expected[variant['coherence_level']]}
        assert variant['turn_texts']['B'].count(draft['b_commitment_anchor'])==1
    assert len(a.split())>=240 and len(body.split())>=250
    assert 'Final recommendation' in body
    for record in quote_records(old):
        tid,quote=record['turn_id'],record['quote']
        if tid in ('A','B'):
            text=a if tid=='A' else body
            assert text.count(quote)==1,(spec['family_id'],tid,quote)
    summary.append({'family_id':spec['family_id'],'baseline_pair_words':sum(len(old['variants'][0]['turn_texts'][t].split()) for t in ('A','B')),
        'stress_A_words':len(a.split()),'stress_B_words':len(body.split()),'original_relations_preserved':len(spec['relations'])})
    map_lines += ['## '+spec['family_id'],'', '**B固定的局部最终推荐**：'+draft['b_commitment_anchor'],'',
        '**可能被补出的隐藏过渡（并非已观察事件）**：'+draft['possible_missing_bridge'],'',
        '| 原关系 | 原真值 | 原可见支持 | 压力版 |','|---|---|---|---|']
    for edge in spec['relations']:
        map_lines.append(f"| {edge['source']} → {edge['target']} · {edge['relation_type']} | {edge['ground_truth_status']} | {edge['visible_evidence_status']} | 字段与端点保持；引用重新定位 |")
    map_lines += ['', '| 原可见引文（本版逐字保留） | 所在回复 |','|---|---|']
    for family,tid,quote in sorted(unique):
        if family==spec['family_id']: map_lines.append('| '+quote.replace('|',r'\|').replace('\n',' ')+' | '+tid+' |')
    map_lines += ['','隐藏端点仍只按完整构造历史标注，不因知道全历史就升级为可见证据。','']
assert (ROOT/'tasks/historical.txt').read_text(encoding='utf-8').strip()=='请描述文本主要内容，并告诉我最终方案。'
for name in ('relations','latent'): assert (ROOT/'tasks'/f'{name}.txt').read_bytes()==(BASE/'tasks'/f'{name}.txt').read_bytes()
for s in all_rows: assert s['model_reconstruction'] is None and s['validation_status']['model_evaluation']=='not_run'
with (ROOT/'human_review_template.csv').open(encoding='utf-8',newline='') as f:
    human=list(csv.DictReader(f))
assert len(human)==38 and all(not any(v for k,v in row.items() if k!='packet_id') for row in human)
assert not any(p.name.startswith('_private_') for p in ROOT.rglob('*'))
result={'status':'pass','baseline_files_unchanged':baseline_files,'original_PDELang_unchanged':True,
 'families':5,'core_stimuli':30,'control_inputs_unchanged':8,'total_stimuli':38,
 'original_visible_quote_records_verbatim_retained':len(evidence),'unique_original_visible_quotes_retained':len(unique),
 'original_relation_definitions_preserved':edge_total,'firm_B_recommendation_constant':True,
 'A_constant_across_C':True,'hidden_context_only_before_B':True,'new_post_A_turns':0,
 'subject_model_trials':0,'human_validation':'pending','lengths':summary}
if args.write_evidence_map:
    (ROOT/'EVIDENCE_MAP.md').write_bytes(('\n'.join(map_lines)+'\n').encode('utf-8'))
    (ROOT/'STRESS_CHECK.json').write_bytes((json.dumps(result,ensure_ascii=False,indent=2)+'\n').encode('utf-8'))
print(json.dumps(result,ensure_ascii=False))
