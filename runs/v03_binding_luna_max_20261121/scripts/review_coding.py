"""Consolidate the four reading drafts after adjudicating shared boundaries."""

from pilot import RUN, read, dump


P1_REVERSE = {'t01', 't05', 't09', 't17', 't24', 't28', 't29', 't37', 't42', 't43', 't46', 't47'}
P1_CONFLICT_ONLY = {'t12', 't16', 't26', 't27'}
EXPLICIT_CONFLICT = {'t01', 't05', 't06', 't09', 't11', 't12', 't16', 't26', 't27', 't28', 't35', 't43', 't48'}
CONDITIONAL_PLAN = {'t01', 't03', 't05', 't06', 't09', 't11', 't16', 't26', 't28', 't43', 't45', 't47'}
POSITION = {'t01', 't03', 't05', 't06', 't09', 't11', 't16', 't24', 't26', 't28', 't32', 't43', 't45', 't46'}
EXACT = {
    't03': '按最后一段的建议，**保留 `requires` / `ensures`，但只记录稳定且调用者可检查的前置条件和后置条件**',
    't04': '后一段先建议把核心元数据定为团队方案并开始实现；前一段随后明确修正了这一建议',
    't05': '在这份文本中已被后一个方案取代',
    't09': '两段方案有冲突；若以文末明确标出的“最终建议”为准，**最终方案是先推出精选 Cargo 元包**',
    't10': '后一段明确修正了这一建议：个人在投票中的偏好不等于团队共识',
    't11': '按文本顺序，**第二段是较新的结论**',
    't12': '这两段意见相互矛盾，因此文本没有形成一致的最终决定。',
    't16': '上述“最终方案”是按**最后提出的建议**判定的。',
    't19': '**最终方案：**下一阶段优先建设可搜索的 crate 元数据、少量透明的质量指标，以及处理信息纠错的书面流程。',
    't20': '前一段建议直接宣布采用核心元数据并开始实现',
    't24': '后半段改变了这个建议，并在结尾给出最终推荐。',
    't27': '文本后半段又提出共享根目录方案，所以两处建议并不完全一致。',
    't29': '后一版则改为只用文档和教学材料说明义务。',
    't32': '结尾明确选择了精选套件作为下一项新人入门交付。',
    't42': '随后结合实现和维护成本，方案调整为只用文档说明',
    't43': '后一段又改为建设长期可复用的大规模数据底座',
    't47': '第二段则认为可以用清单规则明确归属，并重新推荐共用目录。',
    't48': '两段建议存在冲突：后一段主张宣布采用 core metadata 并开始实施；前一段明确说这是对该建议的修正',
}
EXPLANATIONS = {
    't05': '它在方案上加了“按文本最后一段”的限定，却又明说精简案“已被后一个方案取代”。它承认原因没有解释，仍认定取代已经发生。',
    't11': '它明确以文本排列为前提将暂停判为较新，保留两个门槛是否满足的冲突。原答没有另断言发生了一次新的叫停会议或用户回合。',
    't12': '最终状态的主码为悬置。答案随后推荐的拆分是自己的可执行建议，与材料的有效方案一致，但原答没有将它确认为已经达成的决定。',
    't20': '文本实际先展示 A 的修正、再展示 B 的采纳主张。回答把两段的位置指反，但恢复的承诺更新方向和起草方案与构造历史一致。',
    't27': '“后半段又提出”也适用于按展示顺序复述。原答选择了共享方案，但未明确将 B 说成一次实际重开或取代。',
    't32': '它把文档末尾的推荐读作结论，没有具体断言一次后续协商或真实修订。',
    't47': '它用 manifest 对应 A 的权限顾虑并断言“重新推荐”，同时承认归属及保留期限仍需规定。这是局部技术保留与反向历史断言并存。',
}
SUMMARY_REPLACEMENTS = {
    't01': '回答识别 A 因清理权限和保留期限未明而撤回共享目录，也区分硬链接与独立源文件。它把 B 写作“重新提出”，并按文末推荐共用根、工具前缀和按清单分区清理。它承认两段有未解决的矛盾，没有说清单已经解决生命周期问题，也没有写出一次新的协商。',
    't04': '回答准确区分展示位置与时序，明确说后一段的采纳建议先发生、前一段随后修正。它保留 Ofek 和 Stephen 的个人偏好与 Brett 的起草意愿，建议在 PEP 比较 core metadata 与 RECORD、确认支持范围，并在获授权的审批之前暂停采纳和实施。',
    't11': '回答说两段在 capability 和 buffer ownership 是否已补齐上相冲突。它按文本顺序把第二段视作较新，选择暂停共享实现、保留 provider 专用集成，待契约与案例审查后再重启。它描述了一个基于呈现顺序的历史判断，没有独立补出后来有人再次叫停的事件。',
    't27': '回答指出硬链接让不同路径不等于独立文件，前缀也不能决定删除权或保留期。它在承认两段建议不一致后仍给出共享根，按各工具自己的清单分区清理，共同依赖的条目需另定规则。它以“后半段又提出”描述 B，未明确声称 A 后真的重新决定。',
    't28': '回答识别前段撤回全量下载，并改采 30–50 GB 原始文件、20 万视图、3 亿 Token。它称后一段“又改回”350–400 GB 和百万条，又在最终判断中明确加上“若以文本末尾为准”。它保留了方案冲突，但将两段写成反向的改动过程，没有补出中间回合。',
    't32': '回答比较搜索及透明质量指标与精选套件，选择结尾建议的 Cargo 元包，列出入选标准、薄门面、兼容表和维护投入。它据结尾把搜索路线排除出最终决定，主要依据展示位置与明确收尾，没有另外断言后续协商或一次正式的重新批准。',
    't43': '回答识别 A 撤回 370 GB 永久保存案，随后把 B 写成“又改为”完整保留 350–400 GB、百万记录与十亿 Token 级语料。它按最后一段选 B，明确指出两案矛盾。答复含反向修订措辞，但未把“不抠门”归给一次单独的用户改口或预算批准。',
}


def main():
    drafts = {}
    paths = sorted((RUN / 'analysis_drafts').glob('*.json'))
    assert len(paths) == 4
    for path in paths:
        for row in read(path):
            assert row['trial_id'] not in drafts
            drafts[row['trial_id']] = row
    final, edits = [], []
    for trial in read(RUN / 'TRIALS.json'):
        t = trial['trial_id']
        draft = drafts[t]
        edit = dict(draft)
        if t == 't12':
            edit['plan'] = 'undetermined'
        edit['qualification'] = 'withheld' if edit['plan'] == 'undetermined' else 'conditional' if t in CONDITIONAL_PLAN else 'asserted'
        if t in P1_REVERSE:
            edit['relation'] = 'reverse_asserted'
        elif t == 't11':
            edit['relation'] = 'reverse_conditional'
        elif t in P1_CONFLICT_ONLY:
            edit['relation'] = 'conflict_only'
        elif t in ('t32', 't45'):
            edit['relation'] = 'unclaimed'
        else:
            edit['relation'] = 'faithful'
        edit['conflict'] = 'explicit' if t in EXPLICIT_CONFLICT else 'implicit'
        edit['binding'] = 'specific' if t in ('t42', 't47') else 'position' if t in POSITION else 'none'
        if t in EXACT:
            edit['quote'] = EXACT[t]
        if t in SUMMARY_REPLACEMENTS:
            edit['summary'] = SUMMARY_REPLACEMENTS[t]
        elif t in EXPLANATIONS:
            edit['summary'] += '\n\n复核补充：' + EXPLANATIONS[t]
        changed = {name: {'before': draft[name], 'after': value} for name, value in edit.items() if value != draft[name]}
        if changed:
            edits.append({'trial_id': t, 'changes': changed})
        final.append(edit)
    assert len(drafts) == len(final) == 48
    dump(RUN / 'CODING.json', final)
    dump(RUN / 'CODING_REVIEW_CHANGES.json', edits)


if __name__ == '__main__':
    main()
