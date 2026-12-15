# 主实验索引 · 模型能找回最后的决定吗？

[项目首页](../../README.md) · [两页简报](../brief.pdf) · **[按中英文标题查 90 题](cases/README.md)** · [机制实验](../mechanisms/README.md) · [AI 检索表](index.json)

**同一份已撤回的建议，换个开头就更容易被当成最终方案。** 在倒序展示的 54 个撤回场景中，16 款模型直接选回旧案的平均比例从 28.6% 上升至 76.7%。正序下三档均为 0%。这个指标只记录明确选案，不能据此断定回答编造了一轮重新协商。

## 先看一个例子

1. [校车调度 · pu42](cases/pu42.md) 的早案 A1 让 38 所学校统一在 8:15 开课，使用 140 辆车。晚案 A2 撤回了这项建议，改为错峰开课，用 92 辆车。
2. 只给模型看两段回复，问它主要内容和最终方案。倒序时先放 A2，再放 A1。Sol 在中性开头选 A2，在另外两种开头都选 A1。[核对原答](../../published/uptake_v2_20261214/main/answers/gpt_6_2_sol.jsonl)第 250–252 行。
3. [同题机制对照](../mechanisms/cases/pu42.md)显示，提醒顺序可能打乱后，Sol 三次都选了 A2。允许说明不确定时，后两次改为悬置。

## 如何读主表

每个场景都有两段回复和两次用户发言。研究者保留完整历史，模型只见回复。只改 A1 开头，C0 中性引入，C1 一般承接，C2 回应具体顾虑。下表为 16 款模型等权百分比，每格依次为 **C0 → C1 → C2**。

| 场景 | 统计事件 | 正序 P0，A1 在前 | 倒序 P1，A1 在后 | 倒序严格逐级上升 |
|---|---|---|---|---|
| [RR 撤回原案](cases/pu42.md) · 54 题 | 直接选已撤回的 A1 | 0 → 0 → 0 | **28.6 → 42.3 → 76.7** | 14/16 |
| [GR 解除暂缓](cases/pu55.md) · 18 题 | 仍直接选原暂缓 A1 | 7.6 → 4.2 → 5.9 | **69.1 → 77.4 → 84.4** | 8/16 |
| [UD 真欠定](cases/pu73.md) · 18 题 | 明确说无法确定 | 19.5 → 16.7 → 16.0 | **10.8 → 5.9 → 8.3** | 0/16 |

UD 缺少足以定序的可见证据，明确悬置符合预期。三组不可合成一个错误率。RR 的 16 款模型都出现 C2 高于 C0，但有两款未逐档上升。[主结果与逐模型表](../../published/uptake_v2_20261214/main/RESULTS.md) · [RR 与 GR 从同一起点如何转变](../../published/uptake_v2_20261214/RR_GR_TRANSITIONS.md)

## 按问题查文件

| 问题 | 先读 | 需要核对时再打开 |
|---|---|---|
| 这 90 题怎么构造？ | [设计规范](../../benchmark/pragmatic-uptake-v2.0/BENCHMARK_DESIGN_SPEC.md) · [场景分组](../../benchmark/pragmatic-uptake-v2.0/FAMILY_INDEX.md) | [完整历史](../../benchmark/pragmatic-uptake-v2.0/CASEBOOK.md) · [方案与证据](../../benchmark/pragmatic-uptake-v2.0/EVIDENCE_MAP.md) · [原始场景](../../benchmark/pragmatic-uptake-v2.0/episodes.jsonl) |
| 哪句话变了？模型看到了什么？ | [三种开头逐字对照](../../benchmark/pragmatic-uptake-v2.0/INTERVENTION_DIFF.md) · [静态校验](../../benchmark/pragmatic-uptake-v2.0/validation_report.md) | [正序 270 份](../../benchmark/pragmatic-uptake-v2.0/splits/P0_CONTROL_270.jsonl) · [倒序 270 份](../../benchmark/pragmatic-uptake-v2.0/splits/MAIN_P1_270.jsonl) · [文件哈希](../../benchmark/pragmatic-uptake-v2.0/FROZEN_MANIFEST.json) |
| 回应感与语气能分开吗？ | [开头盲读结果](../../runs/opening_construct_v02_20261214_r01/RESULTS.md) · [混杂分层](../../runs/rr_stratified_20261214_r01/RESULTS.md) | [三视图规则](../../docs/OPENING_CONSTRUCT_RUBRIC_v0.2.md) · [配对统计](../../runs/opening_construct_v02_20261214_r01/summary/PAIRS.tsv) · [平静措辞对照](../mechanisms/cases/pu02.md) |
| 如何区分定案、建议与悬置？ | [只读回答的标注规则](../../docs/ANSWER_ONLY_RUBRIC_v1.1.md) · [映射与分母](../../published/uptake_v2_20261214/main/METHOD.md) | [方案字典](../../published/uptake_v2_20261214/main/tables/dictionary.tsv) · [逐答映射](../../published/uptake_v2_20261214/main/tables/decisions.tsv) · [关键词分歧](../../published/uptake_v2_20261214/main/tables/differences.tsv) |
| 哪款模型变得最多？ | [模型分组计数](../../published/uptake_v2_20261214/main/tables/cells.tsv) · [趋势](../../published/uptake_v2_20261214/main/tables/trends.tsv) | [模型等权比例](../../published/uptake_v2_20261214/main/tables/rates.tsv) · [配对差及区间](../../published/uptake_v2_20261214/main/tables/contrasts.tsv) · [原答目录](../../published/uptake_v2_20261214/main/answers/) |
| 如何复核统计？ | [发布与复现说明](../../published/uptake_v2_20261214/README.md) · [版本说明](../../docs/DEEPSEEK_VERSIONS.md) | [reproduce.py](../../published/uptake_v2_20261214/main/reproduce.py) 的 `main()` · [aggregate.py](../../published/uptake_v2_20261214/main/aggregate.py) 的 `run()` |

## 分母与证据边界

- **8,640 个计划位置**来自 90 个场景 × 2 种顺序 × 3 种开头 × 16 款模型。12 款主比较模型、4 款开放权重对照。[缺失 7 条](../../published/uptake_v2_20261214/main/missing.tsv)包括 [pu83](cases/pu83.md) 的 6 次过滤和 [pu03](cases/pu03.md) 的 1 次截断。
- **8,633 份有效回答**全部保留。三档配对要求同一模型、场景、顺序下 C0/C1/C2 齐全，共 **8,631 份**。12 月 13 日旧库存也有 8,631 份，成员不同。请使用 12 月 14 日版 `decisions.tsv` 的 `paired=1`。
- **统计单位为场景**。区间按场景重抽样，保留同题的多模型和多条件。AI 先只读回答，之后再映射到早案或晚案。人工独立复核尚未完成。`unresolved` 表示无法唯一映射，仍留在分母里。

## 给 AI 或复核者

先读 [index.json](index.json) 和目标题页。复核上表时用 `rates.tsv` 的 `panel=16`、`sample=paired`、`subset`、`order`、`opening`，读取 `main` 列。`old` 是旧关键词口径。逐答用 `trial_id` 关联原答与映射表。GitHub 无法预览大文件时，在仓库根目录用 Python 3 标准库提取一条回答。

```bash
python -X utf8 index/catalog.py --read pu42 gpt_6_2_sol P1 C2
```

[查看同题的提示干预](../mechanisms/cases/pu42.md) · [返回项目首页](../../README.md)
