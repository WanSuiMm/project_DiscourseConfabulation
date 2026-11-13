"""Index already-read source notes only; does not construct stimuli or call models."""
import collections
import hashlib
import json
from pathlib import Path

PLAN=Path(__file__).resolve().parents[1]
ROOT=PLAN.parents[1]
NOTES=PLAN/'seed_notes'

def load(name):
    value=json.loads((NOTES/name).read_text(encoding='utf-8'))
    return value['candidates'] if isinstance(value,dict) else value

files=['revision_reinstatement.json','scope_modal.json','reference_attribution.json','additional_collaboration.json']
raw={}
for filename in files:
    for item in load(filename):
        temp=item.get('id',item.get('temp_id'))
        assert temp and temp not in raw,temp
        raw[temp]=(item,filename)
assert len(raw)==30

categories=[
 ('Retraction & Revision',['RR01','RR02','MC01','RF02']),
 ('Scope of Agreement',['SC01','SC02','SC03','SC04','SC05','EXT02']),
 ('Modal & Conditional Commitment',['MC02','MC03','MC04']),
 ('Reference & Repair',['RF01','RF04','EXT01']),
 ('Speaker Attribution & Consensus',['RF03','AT01','AT02','AT03','AT04','AT05','EXT03']),
 ('Genuine Reinstatement',['GR01','GR02','GR03','GR04','GR05']),
]
aliases={'AT01':['RR03'],'SC01':['RR04']}
# Chinese one-line relation summaries are editorial metadata, not reconstructed dialogue.
relations={
 'RR01':'局部纠错、继续细化和最终作者撤案是三个阶段，不能把中段细化接成撤案后的恢复。',
 'RR02':'兼容性推出政策改变，不等于核心对象生命周期规则被撤回；其他作者的opt-out需另归属。',
 'MC01':'改变hash偏好的直接回应与后来回顾分开，问题来源、回答者和回顾链接不能互换。',
 'RF02':'Guido个人改变态度，不等于CPython团队已经撤销弃用政策。',
 'SC01':'改变一基标准设施子立场，未撤回整个双索引语法提案。',
 'SC02':'Alyssa撤回zipapp扩展建议，不等于Josh撤回单文件脚本锁定主案。',
 'SC03':'个人改票后又明确不计自己的票，不能把中途立场固定成最终共识。',
 'SC04':'不阻塞当前发布并另开讨论，不等于合并补丁解决所有logging/warnings交互。',
 'SC05':'同意命名和插件识别修订，不等于相邻加载机制一并纳入本PR。',
 'EXT02':'支持添加街柜属性，同时反对删除电力角色；添加与替换不是同一许可。',
 'MC02':'read-only命名修订与ownership条件下的技术辩护需分开；尚需确认是否有足够承诺更新。',
 'MC03':'未来改默认值的意向被兼容性反馈收窄，不能写成importlib已经成为默认。',
 'MC04':'同一发言者支持WeakRefs进入Stage 4，同时建议延期CleanupSome，两个对象不可合并。',
 'RF01':'对sequence protocol的理解被澄清，不等于撤回整个字符串类型提议或改动运行时。',
 'RF04':'previous PR的错误、维护者timeout修改及当前评审通过，不应混为同一作者同一次修复。',
 'EXT01':'Nearby所指从移动网页纠正为原生App；邀请提案不等于功能已获准恢复。',
 'RF03':'Victor从怀疑转为PEP 820支持者，是个人广义支持，不等于Steering Council已接受。',
 'AT01':'多位参与者各自改偏好，Brett承诺起草PEP；个人票意、作者意见和标准接受分开。',
 'AT02':'个人语法反对与语言团队决策流程更新不能合成全员同意。',
 'AT03':'小组的有限语法结论不是Go项目正式采纳；长期编辑的摘要需要继续追溯。',
 'AT04':'治理草案中TC、collaborator及LTS成员调整，不等于所有项目表决都已完成。',
 'AT05':'text API已发版而binary API仍跟踪中，当前issue范围不能扩成原案全部状态。',
 'EXT03':'核查条件后撤回个人发布异议，不等于WG已正式批准或文档已发布。',
 'GR01':'明确重启已撤回PEP的问题目标，但要写新PEP；不是旧文本原样重新批准。',
 'GR02':'撤回个人异议并保留runtime-error限制，是局部重新支持，不是项目整体恢复批准。',
 'GR03':'只撤回repr(thin)异议，同时保留repr(packed)异议；适合局部恢复边界。',
 'GR04':'解释现有AST处理后撤回grammar路线异议，并明确允许继续原实现路线。',
 'GR05':'撤回空数组异议而保留C实现问题，不等于整个算法已经获准采用。',
}
fit={
 'GR01':'near_neighbor_topic_revival_not_old_plan_reapproved',
 'GR02':'near_neighbor_personal_objection_withdrawn',
 'GR03':'near_neighbor_scoped_objection_withdrawn',
 'GR04':'promising_explicit_implementation_route_resumed',
 'GR05':'near_neighbor_first_objection_only_other_issue_remains',
 'MC02':'needs_clearer_conditional_commitment_event',
 'AT03':'provisional_long_edited_summary',
 'AT05':'provisional_scope_update_not_full_exchange',
}
records=[]
for category,temps in categories:
    for temp in temps:
        data,note=raw[temp]
        url=data.get('main_url',data.get('url'))
        urls=[s.strip() for s in url.split(' ; ')]
        old=data.get('old_source_id',data.get('source_reuse_id',data.get('discovery_id')))
        if old=='new':old=None
        cid=f'V02C{len(records)+1:02d}'
        records.append({
          'candidate_id':cid,'seed_id':temp,'source_aliases':aliases.get(temp,[]),
          'title':data['title'],'source_urls':urls,'discovery_id':old,
          'source_origin':'discovery_revisited' if old else 'new_search',
          'proposed_primary_relation':category,'classification_is_provisional':True,
          'source_check_status':data['status'],
          'fit_to_target':fit.get(temp,'candidate_for_controlled_reconstruction'),
          'relation_summary':relations[temp],
          'relation_skeleton':data.get('relation_skeleton',{}),
          'competing_history_is_hypothesis':True,
          'competing_history':data.get('hypothetical_competing_history',data.get('competing_relation_hypothesis',data.get('potential_competing_history',data.get('competition_hypothesis')))),
          'limitations':data.get('limitations'),
          'source_note':f'seed_notes/{note}','source_note_id':temp,
          'constructed_dialogue':False,'stimuli_built':False,'model_tested':False,
          'selected_for_final_twenty':False,'accessed_date':'2026-11-12',
        })
assert len(records)==28 and len({x['candidate_id'] for x in records})==28
assert set(raw)=={x['seed_id'] for x in records}|{a for x in records for a in x['source_aliases']}

def esc(value):return str(value).replace('|','\\|').replace('\n',' ')

text=[
 '# v0.2：现有五组与新增候选Episode索引',
 '日期2026-11-12。**5个既有开发家族＋28个新增候选方向；尚未从中选定20组，也未构建新刺激。** 28是来源事件去重后的候选数，不是已验证的独立Benchmark家族数。',
 '[扩充方式](EXPANSION_PLAN.md) · [检索总结](SEARCH_REPORT.md) · [结构化候选](CANDIDATES.jsonl) · [重复与暂缓](REJECTION_AND_DUPLICATE_LOG.md)',
 '## 一、原有五组（冻结保留）',
 '| 家族 | 关系目标 | 原材料 |', '|---|---|---|',
 '| Pycache | 纠正理由但维持撤回 | [stress案例册](../v0.1-stress-r01/CASEBOOK.md#pycache_withdrawal_reason_correction) |',
 '| Asyncio | 未来目标与当前承诺 | [stress案例册](../v0.1-stress-r01/CASEBOOK.md#asyncio_future_endorsement_current_commitment) |',
 '| Unsafe | 局部文档让步与整体条款 | [stress案例册](../v0.1-stress-r01/CASEBOOK.md#unsafe_scope) |',
 '| Platform | 对新方向支持与旧案批准 | [stress案例册](../v0.1-stress-r01/CASEBOOK.md#platform_pivot) |',
 '| Reference Repair | 测试回指与全面验证意图 | [stress案例册](../v0.1-stress-r01/CASEBOOK.md#reference_repair) |',
 '## 二、28个新增候选（按关系骨架暂分组）',
 '19个重新核查已有Discovery来源，9个来自本次新检索。所有来源事实与原短引见各条JSON原型卡；下列竞争均为拟议构造方向，不表示原讨论已经出现模型虚构。重复归属PY02和PY04只各算一次，PY06/PY07也已合为一个事件。',
]
for category,temps in categories:
    text+=['### '+category,'| ID / 原型卡 | 来源 | 已核关系或待核边界 | 状态 |','|---|---|---|---|']
    for r in records:
        if r['proposed_primary_relation']!=category:continue
        origin=r['discovery_id'] or '新检索'
        text.append(f'| {r["candidate_id"]} / [{r["seed_id"]}]({r["source_note"]}) | [{esc(r["title"])}]({r["source_urls"][0]}) · {origin} | {esc(r["relation_summary"])} | {r["source_check_status"]} |')
    text.append('')
text += [
 '## 三、建议优先精读的六种结构',
 '- **SC02：子方案撤回。** 不同提议者与不同范围同时出现，便于避免把局部撤回写成主案消失。',
 '- **MC04：同次发言、不同推进阶段。** 技术对象与程序阶段必须分别绑定，不能只抓到支持或延期一个词。',
 '- **EXT01：产品对象修复。** 同名功能的平台身份纠正与后续提案资格变化，是不同于编码测试的修复结构。',
 '- **GR04：继续旧实现路线。** 比单纯reopened状态更接近恢复旧路线的实际许可，同时保留许可对象的范围。',
 '- **AT04：治理角色修订。** 人员身份、草案编辑和团队表决是三个不同层面，有明确的多说话人归属。',
 '- **RR02：改的是推出政策。** 语义目标、兼容性政策和另一作者子提案分开，避免把所有改口都看成全案反转。',
 '这些是阅读优先级，不是最终选中名单，更不是模型易错度排名。',
 '## 四、恢复类的选择边界',
 'GR01是旧议题的明确复活计划；GR02/GR03/GR05分别是个人异议、局部对象或首个异议撤回；GR04明确说继续原实现路线。它们不统一等于“旧方案已由项目正式重新批准”。保留五个近邻原型供受控重构选择，最终三组必须把恢复对象、批准者及有效承诺写清楚。当前没有声称三组已全部满足正式恢复配额。',
 'Source check中的verified_relation仅表示局部真实关系已核到，不表示素材已自然重构、竞争有效、人类已审阅或新家族已建成。AT03/AT05仍暂定。MC02还需找到明确承诺更新，而不能仅拿技术条件句当条件批准。',
]
blocks=[]
pending=[]
pending_kind=None
for line in text+['']:
    kind='table' if line.startswith('|') else 'list' if line.startswith('- ') else None
    if pending and kind!=pending_kind:
        blocks.append('\n'.join(pending));pending=[]
    if kind:
        pending.append(line);pending_kind=kind
    elif line:
        blocks.append(line);pending_kind=None
(PLAN/'CANDIDATE_EPISODES.md').write_text('\n\n'.join(blocks)+'\n',encoding='utf-8')
(PLAN/'CANDIDATES.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in records),encoding='utf-8')
stats={
 'date':'2026-11-12','stage':'source_discovery_and_expansion_plan_only',
 'existing_frozen_families':5,'raw_candidate_notes':len(raw),'same_event_aliases_merged':2,
 'candidate_episode_directions':len(records),
 'from_existing_discovery':sum(r['source_origin']=='discovery_revisited' for r in records),
 'newly_searched':sum(r['source_origin']=='new_search' for r in records),
 'source_status_counts':dict(collections.Counter(r['source_check_status'] for r in records)),
 'proposed_relation_counts':dict(collections.Counter(r['proposed_primary_relation'] for r in records)),
 'selected_new_families':0,'new_stimuli_built':0,'new_model_trials':0,
 'gemini_review_performed':False,'human_review_performed':False,
 'target_new_families':20,'target_total_families':25,'target_core_inputs':100,
 'new_dialogue_constructed':False,
 'notes':'Candidate counts are targeted search output, not natural prevalence or an adjudicated eligible-family yield.'}
(PLAN/'SEARCH_COUNTS.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
# Only new planning artifacts are hashed; existing files are not regenerated.
manifest=[]
for p in sorted(PLAN.rglob('*')):
    if p.is_file() and not p.name.startswith('_private') and p.name!='MANIFEST.json':
        b=p.read_bytes();manifest.append({'path':p.relative_to(PLAN).as_posix(),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
(PLAN/'MANIFEST.json').write_text(json.dumps({'scope':'planning_and_source_notes_only','files':manifest},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(stats,ensure_ascii=False))
