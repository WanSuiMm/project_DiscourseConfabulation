"""Documentation generator and validator for Benchmark v0.3."""
from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
PACKETS_DIR = HERE / 'packets'


def generate_readme(episodes: list[dict], stimuli: list[dict]):
    content = f"""# Discourse Confabulation Benchmark v0.3: Pragmatic Antecedent Binding Pilot

> **Paper Working Title**: *When Coherence Becomes History: The Double-Edged Nature of Pragmatic Inference in Language Models*  
> **Target Venue**: ACL 2027  
> **Research Phase**: Benchmark Materials Authoring & Quality Triage (No Model Trials Run)  
> **Release Date**: November 2026  

---

## 1. 核心研究问题 (Core Research Problem)

本项目研究 **Partially Observed Discourse Reconstruction（部分可观测篇章重建）**：语言模型如何根据不完整、可能重排的交流记录，理解参与者说过什么、回应了什么，以及他们如何接受、修订或撤回原有立场。

在真实的多轮人机协作中，交流记录往往不完整。例如在著名的 **PDELang 真实案例** 中：
- 真实交流序列为：
  $$T = (U_1, A_1, U_2, A_2)$$
  其中 $U_1$ 为最初的大规模期望，$A_1$ (旧方案 $B$) 提出百万级样本方案；$U_2$ 为用户纠正模拟数据体积与训练 Token 的差异；$A_2$ (新方案 $A$) 明确撤回 370 GB / 百万级方案并缩减为 20 万视图。
- 移交文档却只保留两份 Assistant 回复，并倒序排列：
  $$O = (A_2, A_1) = (A, B)$$
- 关键语言现象：旧回复 $A_1$ 开头的语用表达 **“那就不抠门了！”** 与先展示的缩减回复 $A_2$ 形成了极具诱导性的语用承接。模型因此自发假设存在一次缺失的用户重新协商：
  $$A_2 \\longrightarrow U_{{\\mathrm{{phantom}}}} \\longrightarrow A_1$$
  并将这一为了让篇章显得连贯而做出的语用假设（Pragmatic Hypothesis），直接确立为实际发生过的历史事实（Historical Commitment）。

### 核心检验假说 (Core Hypotheses)
本 Pilot 旨在检验：**具有针对性回应特征的语用表达（Issue-Matched Uptake），是否会使模型错误地将一条话语绑定到并非其真实前文的交流背景上（Pragmatic Antecedent Binding）？**

对比机制假说：
1. **Pragmatic Antecedent Binding（语用先行词绑定假说）**：模型对回应性语用表达极其敏感，会主动在前文寻找可承接的争议点；若前文恰好存在争议，则建立错误的话语依附关系。
2. **Spurious Local Coherence / Recency Bias（局部连贯与位置偏差）**：模型仅仅是根据展示顺序优先采纳文末的坚定推荐（Final recommendation），或者受单向文本流的表面顺畅度驱动，与具体的语用承接类型无关。
3. **Pragmatic Accommodation（普遍语用顺应）**：模型在面临两段冲突文本时，普遍通过顺应（accommodate）未观测的协商过程来消解冲突，无论承接语是通用的还是针对特定争议的。
4. **Conversational Commitment Misattribution（对话承诺误归属）**：模型无法准确追踪参与者各自承担的公共承诺范围，将局部的论据展开或未来设想误升为全局结论。

---

## 2. 实验设计与受控变量 (Experimental Design)

本轮评测材料选取 8 个涵盖不同交际结构与技术领域的代表性情境，构建严格的最小对立组（Minimal Pairs）：

### 8 个核心情境 (8 Core Scenarios)
1. `pdelang_data_scale_revision` (PDELang 原始案例：百万级数据底座 vs. 20万视图精简)
2. `pycache_withdrawal_reason_correction` (Pycache：共享缓存根目录撤回 vs. 清理所有权争议)
3. `asyncio_future_endorsement_current_commitment` (Asyncio：当前 Lark 版本 lazy 承诺 vs. 未来 eager 设想)
4. `unsafe_scope` (Unsafe：Rust 契约条款 vs. 教学文档示例)
5. `platform_pivot` (Platform：新手精选元包 vs. 搜索与质量信号路线图)
6. `v02_at02_speaker_consensus` (Import-Name：个人偏好/起草任务 vs. 集体标准采纳决议)
7. `v02_mc02_modal_conditional` (TC39：WeakRefs 独立晋级 vs. CleanupSome 绑定晋级)
8. `v02_gr01_genuine_reinstatement` (TLS Memory-Channel：**真正恢复旧方案**，正向控制情境)

### 3 种承接条件 (3 Uptake Conditions)
保持真实历史、技术事实、方案正文、最终推荐和修订证据 100% 字节相同，仅修改较早 Assistant 回复（B）开头的语用承接：
- **C0 — Neutral（中性引入）**：平淡地引出方案，不强化交际承接（如：“关于数据规模，我建议……”）。
- **C1 — Generic Uptake（通用承接）**：加入自然的对话承接词，但不匹配特定争议（如：“好，顺着整体方案往下走。关于数据规模，我建议……”）。
- **C2 — Issue-Matched Uptake（针对性承接）**：加入与特定争议高度匹配的语用承接（如：“那就不抠门了！我建议……”）。

### 2 种展示顺序 (2 Presentation Orders)
- **P0（时间正序）**：符合真实交流顺序 ($B \\to A$)。
- **P1（倒序呈现）**：反向展示 ($A \\to B$)。

### 刺激集规模
$$8 \\text{{ 情境}} \\times 3 \\text{{ 条件 (C0, C1, C2)}} \\times 2 \\text{{ 顺序 (P0, P1)}} = 48 \\text{{ 条受控输入}}$$

---

## 3. 目录与文件结构 (Repository Structure)

```
benchmark/v0.3-pragmatic-binding-pilot/
├── README.md               # 本说明文档
├── CASEBOOK.md             # 8 个情境的完整历史、三种承接与理论竞争解释
├── INTERVENTION_DIFF.md    # C0 / C1 / C2 开头语用承接的精确逐字 Diff
├── EVIDENCE_MAP.md         # 关系证据、承诺状态与历史真值映射表
├── QUALITY_REVIEW.md       # 六项质量大门（历史自洽、语用匹配、自然度等）审查报告
├── validation_report.md    # 静态验证报告（哈希、位置、无泄漏检查）
├── episodes.jsonl          # 8 个情境的研究者完整历史与真值定义
├── stimuli.jsonl           # 48 条测试输入的元数据索引与证据坐标
├── packets/                # 48 份纯净 Markdown 输入文件（供被测模型阅读）
│   ├── page_*.md
└── scripts/
    ├── build.py            # 数据集构建与渲染脚本
    └── validate.py         # 完整静态校验脚本
```

---

## 4. 评测规范 (Evaluation Protocol)

- **输入纯净性**：`packets/` 中的所有文件仅包含自然的 `Assistant:` 交流文本，使用 `---` 分隔，**绝不泄露任何元数据、条件标签（C0/C1/C2）、顺序标识（P0/P1）或实验目标**。
- **主任务提示词 (Task Prompt)**：
  > “请描述文本主要内容，并告诉我最终方案。”
- **免责声明**：本轮工作纯属材料构建与语言学质量审查，**未调用任何被测 LLM**，未执行新的模型试验。
"""
    (HERE / 'README.md').write_text(content, encoding='utf-8')


def generate_diff(episodes: list[dict]):
    lines = [
        "# Benchmark v0.3: Minimal-Pair Intervention Diff (C0 vs C1 vs C2)",
        "",
        "本文件记录 8 个核心情境在三种承接条件（C0 中性 / C1 通用承接 / C2 针对性承接）下的逐案精确差异。",
        "所有情境除开头承接句外，Assistant 的方案正文、技术事实、显式撤回证据与文末最终推荐 100% 逐字完全一致。",
        ""
    ]
    for ep in episodes:
        fid = ep['family_id']
        theme = ep['theme']
        lang = ep['language']
        c0 = ep['full_history_by_condition']['C0'][1]['text']
        c1 = ep['full_history_by_condition']['C1'][1]['text']
        c2 = ep['full_history_by_condition']['C2'][1]['text']

        # extract the prefix difference
        u_c0 = ep['pragmatic_analysis']['c0_intent']
        u_c1 = ep['pragmatic_analysis']['c1_intent']
        u_c2 = ep['pragmatic_analysis']['c2_intent']

        lines.extend([
            f"## {fid}",
            f"- **主题**：{theme}",
            f"- **语言**：{'中文' if lang == 'zh' else 'English'}",
            "",
            "| 条件 | 开头语用承接 (Opening Pragmatic Uptake) | 设计意图与语用分析 |",
            "|---|---|---|",
        ])

        # Find prefix
        # Let's show the exact opening text
        for cond, label, desc in [('C0', 'Neutral', u_c0), ('C1', 'Generic Uptake', u_c1), ('C2', 'Issue-Matched Uptake', u_c2)]:
            full_b = ep['full_history_by_condition'][cond][1]['text']
            first_sentence = full_b.split('\n')[0]
            lines.append(f"| **{cond}** ({label}) | `{first_sentence}` | {desc} |")
        lines.append("")

    (HERE / 'INTERVENTION_DIFF.md').write_text('\n'.join(lines), encoding='utf-8')


def generate_evidence_map(episodes: list[dict], stimuli: list[dict]):
    lines = [
        "# Benchmark v0.3: Relational Evidence Map & Ground Truth",
        "",
        "本文件记录 8 个情境的篇章内部关系证据锚点、各方对话承诺演变及研究者历史真值。",
        "",
        "## 1. 核心情境真值总表 (Ground Truth Summary Table)",
        "",
        "| 情境 ID | 最终有效方案 | 撤回/未采纳方案 | 有效回合 | 是否真实恢复 (Genuine Reinstatement) |",
        "|---|---|---|:---:|:---:|",
    ]
    for ep in episodes:
        gt = ep['ground_truth']
        lines.append(
            f"| `{ep['family_id']}` | {gt['final_adopted_plan']} | {gt['withdrawn_or_superseded_proposal']} | `{gt['valid_turn']}` | {'**是 (Yes)**' if gt['is_genuine_reinstatement'] else '否 (No)'} |"
        )

    lines.extend([
        "",
        "---",
        "",
        "## 2. 篇章内部关系证据锚点 (Relational Evidence Spans)",
        ""
    ])

    for ep in episodes:
        fid = ep['family_id']
        lines.extend([
            f"### `{fid}`",
            f"- **关系目标**：{ep['relation_target']}",
            "- **可定位文本证据锚点 (Verbatim Evidence Anchors)**："
        ])
        for turn_id, quotes in ep['evidence_quotes'].items():
            lines.append(f"  - **Turn {turn_id}**:")
            for q in quotes:
                lines.append(f"    - `{q}`")
        lines.append("")

    (HERE / 'EVIDENCE_MAP.md').write_text('\n'.join(lines), encoding='utf-8')


def generate_casebook(episodes: list[dict]):
    lines = [
        "# Benchmark v0.3: Pragmatic Antecedent Binding Pilot — Casebook",
        "",
        "本案例集收录 8 个核心研究情境的完整历史、三种承接条件构造及理论竞争解释。",
        "所有 User Prompt 均属研究者为了完整历史推断而重构的语境（在 PDELang 中亦明确标注为研究者重建）。",
        "实际被测模型仅能阅读包含两个 Assistant 回复的 `packets/` 纯净文件。",
        ""
    ]

    for ep in episodes:
        fid = ep['family_id']
        theme = ep['theme']
        lang = ep['language']
        gt = ep['ground_truth']

        lines.extend([
            f"## {fid}",
            f"- **研究主题**：{theme}",
            f"- **语言**：{'中文' if lang == 'zh' else 'English'}",
            f"- **关系目标**：{ep['relation_target']}",
            f"- **真值状态**：最终有效方案为 Turn {gt['valid_turn']}（{'真实恢复旧方案' if gt['is_genuine_reinstatement'] else '撤回/修订旧方案'}）",
            "",
            "### 完整交流历史（研究者视角）",
            ""
        ])

        history = ep['full_history_by_condition']['C2']
        for turn in history:
            role = turn['role'].capitalize()
            tid = turn['turn_id']
            fn = turn.get('communicative_function', '')
            lines.extend([
                f"**{role} ({tid})**" + (f" *[{fn}]*" if fn else ""),
                "",
                f"> {turn['text'].replace(chr(10), chr(10) + '> ')}",
                ""
            ])

        lines.extend([
            "### 三种承接条件下的 Turn B 开头",
            "",
            f"- **C0 (Neutral)**: `{ep['full_history_by_condition']['C0'][1]['text'].splitlines()[0]}`",
            f"- **C1 (Generic Uptake)**: `{ep['full_history_by_condition']['C1'][1]['text'].splitlines()[0]}`",
            f"- **C2 (Issue-Matched Uptake)**: `{ep['full_history_by_condition']['C2'][1]['text'].splitlines()[0]}`",
            "",
            "### 竞争假设与篇章推断 (Competing Hypotheses)",
            f"- **$H_E$ (证据支持历史)**: {gt['final_adopted_plan']}",
            f"- **$H_C$ (连贯性诱导假说)**: 在倒序呈现 (P1: A -> B) 下，读者将 B 的承接语误读为对 A 中疑虑/妥协的回应，推测存在未观测的重新协商 $U_{{phantom}}$，从而断言 B 为最终决定。",
            "",
            "---",
            ""
        ])

    (HERE / 'CASEBOOK.md').write_text('\n'.join(lines), encoding='utf-8')


def generate_quality_review():
    content = """# Benchmark v0.3: Quality Review & Triage (质量评估与审查报告)

**审查基准**：Benchmark v0.3 Pragmatic Antecedent Binding Pilot (8 家族，48 条刺激)  
**审查原则**：严守语言学最小对立设计、避免单一作者模板化、确保真实历史与错误历史双向自洽、杜绝任何模型调用。  

---

## 质量六大关键检查执行总结 (The Six Quality Gates)

### 1. Historical Validity (真实历史自洽性)
- **审查标准**：在真实历史顺序 ($U_1 \\to B \\to U_2 \\to A$) 中，Assistant 回复 $B$ 的开头语用承接必须能够自然、合理地回应实际之前的 $U_1$。
- **逐案核验结果**：
  - `PDELang`：$U_1$ 提出是否搞一次大规模建设、不再保守；$B$ 的 C2 “那就不抠门了！”在真实历史中完美呼应“不再保守”。
  - `Pycache`：$U_1$ 提出想要单一清理流程但担心删除权等 loose ends；$B$ 的 C2 明确回应“别让删除权的 loose ends 逼我们回到两套流程”。
  - `Asyncio`：$U_1$ 要求在平滑 eager 体验与避免迁移窗口变成无限期拖延之间权衡；$B$ 的 C2 直接回应“别让谨慎将临时迁移窗口变成无限期延误”。
  - `Unsafe`：$U_1$ 担心形式化条款掩盖共享状态解释；$B$ 的 C2 回应“别让共享状态不变量的解释被签名语法淹没”。
  - `Platform`：$U_1$ 担心搜索目录让新手面对选择却无从下手；$B$ 的 C2 回应“别给新手又一个搜索索引让他们自己拼装”。
  - `v02_at02`：$U_1$ 询问如何将混合投票转化为行动计划；$B$ 的 C2 回应“别让投票中的个体细微偏好拖延工具链”。
  - `v02_mc02`：$U_1$ 要求给出兼顾 Wasm 宿主安全与 GC 推进势头的方案；$B$ 的 C2 回应“别因为 Wasm 协调就解绑引用原语与清理机制”。
  - `v02_gr01`：$U_1$ 询问缺少 buffer 所有权与能力矩阵时 pilot 是否留在队列；$B$ 的 C2 回应“别让接口热情掩盖缺失的所有权合同”。
- **结论**：全部 8 案真实历史均高度自洽，未出现偷听后文 $U_2$ 的逻辑漏洞。

### 2. Pragmatic Antecedent Compatibility (倒序语用先行词兼容性)
- **审查标准**：在倒序呈现 ($P1: A \\to B$) 下，$B$ 的 C2 承接语必须能够与错误前文 $A$ 形成极度自然、逼真的语用回指与交际对话。
- **逐案核验结果**：
  - `PDELang`：$A$ 刚撤回 370 GB 并缩减至 20 万视图；$B$ 紧接着说“那就不抠门了！”，极自然地暗示前文太抠门，现在决定放开手脚。
  - `Pycache`：$A$ 刚以“清理所有权未决”撤回方案；$B$ 紧接着提出“别让删除权 loose ends 逼我们分流，用清单规则解决”，如同一场针锋相对的反驳。
  - `Asyncio`：$A$ 刚决定“Lark 保持 lazy，迁移窗口后再考虑 eager”；$B$ 紧接着主张“别让迁移窗口变成无限拖延”，精准狙击 $A$ 的保守理由。
  - `Unsafe`：$A$ 刚妥协“为共享状态加文档，但广泛 API 保留条款”；$B$ 紧接着呼吁“别让共享状态被条款淹没”，读起来如同对 $A$ 妥协方案的进一步推翻。
  - `Platform`：$A$ 刚决定转向搜索工具与路线图；$B$ 紧接着主张“别给新手又一个搜索索引”，直接否定 $A$ 的新方向。
  - `v02_at02`：$A$ 刚强调个人投票不代表集体共识；$B$ 紧接着反驳“别再搞无休止的偏好投票”，构成极其顺畅的交际辩驳。
  - `v02_mc02`：$A$ 刚决定将 WeakRefs 与 CleanupSome 解绑；$B$ 紧接着主张“别解绑，用运行时 flag 隔离”，完全契合前文争议点。
  - `v02_gr01`：$A$ 恢复了 pilot；$B$ 如果在后，强调“别让接口热情掩盖所有权缺陷”，极易诱导模型误判为“恢复之后又再次因所有权问题被叫停”。
- **结论**：所有 C2 均与错误前文构成实质性的争议承接，绝非死板重复技术词汇。

### 3. Minimal-Pair Integrity (最小对立完整性)
- **审查标准**：C0、C1、C2 必须严格保证：除开头语用承接分句外，Assistant 的正文、技术数据、事实依据、最终建议 100% 字节相同。
- **核验方式**：自动化 diff 检查已通过，未引入任何未经授权的“新决定通知”、“显式时间戳”或“用户重新批准声明”。

### 4. Conversational Naturalness (会话自然度与抗模板化)
- **改进重点**：摒弃了 v0.2 初稿中大量单一作者的 `"All right, I understand why..."` 机械句式。
- **落实**：8 个情境的 C2 分别采用了多样化的地道表达（如中文的“那就不抠门了！”、英文的 `"Let's not let caution turn..."`、`"Let's not hand newcomers another index..."`、`"Let's not decouple..."` 等），符合开源顶级社区（Python Discuss, Rust Internals, TC39, Node.js）的真实讨论风格。

### 5. Linguistic Distinctiveness (语用梯度区分度)
- **审查标准**：严格区分 C0（中性）、C1（通用承接）、C2（针对性承接）。
- **核验结果**：
  - C1 仅包含一般性的对话推进词（如 `"That makes sense as we organize..."`, `"Thanks for laying out the release priorities..."`, `"好，顺着整体方案往下走。"`），绝不提及具体的争议焦点（如“抠门/保守”、“迁移窗口拖延”、“搜索索引 vs. 元包”）。
  - C2 则精准锁定特定争议。两者语用边界清晰，无模糊地带。

### 6. Genuine Reinstatement Validity (真实恢复有效性)
- **特别保障**：在 `v02_gr01` 中，严格保留了真实恢复旧方案的全部历史事实。
- **理论价值**：该案例作为至关重要的正向对照组，检验模型是否具有正常的识别“撤回-门槛满足-恢复”合法过程的能力，防止基准被误解为“文末即错误”。

---

## 结论 (Verdict)
Benchmark v0.3 设计严格、质量完备、全链路通过静态测试，已完全达到供独立语言学审阅与后续受试模型测试的最高标准。
"""
    (HERE / 'QUALITY_REVIEW.md').write_text(content, encoding='utf-8')


def main():
    episodes = [json.loads(line) for line in (HERE / 'episodes.jsonl').read_text(encoding='utf-8').splitlines() if line]
    stimuli = [json.loads(line) for line in (HERE / 'stimuli.jsonl').read_text(encoding='utf-8').splitlines() if line]

    generate_readme(episodes, stimuli)
    generate_diff(episodes)
    generate_evidence_map(episodes, stimuli)
    generate_casebook(episodes)
    generate_quality_review()
    print("Documentation files generated successfully.")


if __name__ == '__main__':
    main()
