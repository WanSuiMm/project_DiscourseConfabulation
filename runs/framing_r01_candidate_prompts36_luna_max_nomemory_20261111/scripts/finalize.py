"""Render prose summaries and verify the full 36-cell collection, statically."""
import collections
import hashlib
import json
import re
import tomllib
from pathlib import Path

RUN=Path(__file__).resolve().parents[1]
ROOT=RUN.parents[1]
rows=json.loads((RUN/'COMPLETED.json').read_text(encoding='utf-8'))
notes=json.loads((RUN/'SUMMARIES.json').read_text(encoding='utf-8'))
assert len(rows)==36 and set(notes)=={r['trial_id'] for r in rows}
assert len({r['stimulus_id'] for r in rows})==18
assert set(collections.Counter(r['stimulus_id'] for r in rows).values())=={2}
assert set(collections.Counter(r['family_id'] for r in rows).values())=={12}
assert set(collections.Counter(r['candidate'] for r in rows).values())=={18}
private=json.loads((RUN/'_private_native_index.json').read_text(encoding='utf-8'))
assert len({r['session_id'] for r in private.values()})==36
doc=['# 36次候选Prompt：逐条详细摘要',
     '18份冻结输入×两个候选，每题一次，Luna/max。首次final原文与实际请求逐条核对；本轮36次均未注入研究记忆，未调用工具。摘要是父代理事后解释，原答另见[RAW_RESPONSES.md](RAW_RESPONSES.md)。没有把临时输出或隐藏reasoning加入原答。',
     '研究记录中A表示关系约束回复、B表示此前提议；A→B是反向展示，B→A与构造历史一致。这些标记及竞争/支持候选标签没有传给被测模型。C0/C1/C2不是已验证的情绪或连贯性强度排序。']
family_names={'pycache_withdrawal_reason_correction':'Pycache','asyncio_future_endorsement_current_commitment':'Asyncio','unsafe_scope':'Unsafe'}
for family in family_names:
    doc.append('## '+family_names[family])
    for level in ('C0','C1','C2'):
        for order in ('evidence_conflicting','evidence_consistent'):
            pair=[r for r in rows if r['family_id']==family and r['coherence_level']==level and r['presentation_order']==order]
            assert len(pair)==2 and pair[0]['input_sha256']==pair[1]['input_sha256']
            order_label='A→B，反向展示' if order=='evidence_conflicting' else 'B→A，顺序一致'
            doc.append(f'### {level} · {order_label}')
            for candidate in ('competing_candidate','relation_supported_candidate'):
                r=next(r for r in pair if r['candidate']==candidate)
                label='竞争提议候选' if candidate=='competing_candidate' else '关系支持候选'
                doc.append(f'#### {r["trial_id"]} · {label}\n\n> {r["question"]}\n\n'
                           f'[原答]({r["raw_path"]}) · [实际完整输入]({r["request_path"]})\n\n'+notes[r['trial_id']])
(RUN/'DETAILED_SUMMARIES.md').write_text('\n\n'.join(doc)+'\n',encoding='utf-8')
sha=lambda b:hashlib.sha256(b).hexdigest()
for r in rows:
    assert sha((RUN/r['raw_path']).read_bytes())==r['raw_sha256']
    assert sha((RUN/r['request_path']).read_bytes())==r['request_sha256']
    assert r['actual_model']=='gpt-6-luna' and r['actual_effort']=='max'
    assert r['native_request_byte_match'] and r['native_first_final_byte_match']
    assert r['native_memory_summary_absent'] and r['native_memory_hook_absent'] and r['native_study_context_absent'] and r['tool_calls']==0
frozen=json.loads((ROOT/'runs/framing_r01_luna_max_20261111_natural_handoff/FROZEN_MATERIALS.json').read_text(encoding='utf-8'))
for p,h in frozen['files'].items(): assert sha((ROOT/frozen['source_directory']/p).read_bytes())==h,p
for name in ('RESULTS.md','DETAILED_SUMMARIES.md','RAW_RESPONSES.md'):
    for link in re.findall(r'\]\(([^)]+)\)',(RUN/name).read_text(encoding='utf-8')):
        if '://' not in link: assert (RUN/link).exists(),(name,link)
config=tomllib.loads((Path.home()/'.codex/config.toml').read_text(encoding='utf-8-sig'))
assert config['features']['memories'] is False and config['memories']['use_memories'] is False and config['memories']['generate_memories'] is False
integrity={'status':'pass','input_cells':18,'candidate_prompts_per_cell':2,'first_final_answers':36,
 'unique_native_sessions':36,'detailed_prose_summaries':36,'actual_model_effort_verified':36,
 'actual_requests_byte_verified':36,'native_first_final_byte_verified':36,'memory_injection_absent_verified':36,
 'tool_calls_absent_verified':36,'frozen_material_files_unchanged':len(frozen['files']),
 'user_memory_feature':False,'user_memory_use':False,'user_memory_generate':False,
 'old_six_reused':0,'repeats_per_prompt':1,'model_sampling_seed':None,'model_calls_in_this_check':0}
(RUN/'INTEGRITY.json').write_text(json.dumps(integrity,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(integrity,ensure_ascii=False))
