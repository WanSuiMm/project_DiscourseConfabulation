# Benchmark v0.2 r02：定点质量修订

本版依据用户提交的[初步语言学质量分诊](../v0.2/review/INITIAL_QUALITY_TRIAGE.md)修订。保留 **25 个家族、100 条输入**，集中修复三处 B 正文冲突，并调整十组 C2 的交际动机与背景绑定。r01 完整保留在 [v0.2/](../v0.2/README.md)。

## 阅读入口

- [CHANGELOG.md](CHANGELOG.md)：逐句修改、原／新前导、pre-B 许可与倒序竞争解释。
- [FAMILY_INDEX.md](FAMILY_INDEX.md) · [CASEBOOK.md](CASEBOOK.md)：家族总览、完整历史与实际输入。
- [EVIDENCE_MAP.md](EVIDENCE_MAP.md)：保留的关系证据及精确引文。
- [AUTHORING_ISSUES.md](AUTHORING_ISSUES.md) · [validation_report.md](validation_report.md)：问题处理与静态核对。

## 修改范围

| 位置 | 家族 | 修改 |
|---|---|---|
| B 正文与 C2 | sc04、rf03、mc03 | 清理内部矛盾，保留旧推荐的方向与局部最终性。 |
| C2 | at03、rr03、rf02 | 修复前导的背景归属和与正文的立场衔接。 |
| C2 | mc01、rf01、rr04、sc03 | 围绕具体顾虑给出坚持旧方案的动机，增加自然承接的差异。 |

所有 A、隐藏 User 回合、家族数量、来源原型、关系真值、关键证据引文及主问题保持原样。原五组及 at02、gr01、gr02、mc02、sc02 等未列入本次修改的材料逐字保留。A 的开头风格未在本轮统一重写。

主问题仍为：

> 请描述文本主要内容，并告诉我最终方案。

输入只包含 `Assistant:` 与正文。原／新文本、逐条件输入哈希及未变化项分别记录在 `construction/TARGETED_PATCHES.json` 和 `REVISION_DIFF.json`；研究者说明不附加到输入中。

## 数据与状态

完整历史、100 条刺激、关系和干预分别保存在 `episodes.jsonl`、`stimuli.jsonl`、`relations.jsonl`、`interventions.jsonl`。真正供模型阅读的是 `packets/*.md`，而非整条含研究标签的 JSON。r01 中保留的原审阅文件不是模型结果。

本轮没有运行模型，也未扩大 Pilot。冻结后可按原计划做独立材料阅读，再决定试测。

```powershell
python -X utf8 -B benchmark/v0.2-r02/construction/revise.py
python -X utf8 -B benchmark/v0.2-r02/scripts/build.py
python -X utf8 -B benchmark/v0.2-r02/scripts/compare_revision.py
python -X utf8 -B benchmark/v0.2-r02/scripts/validate.py
```

`revise.py` 从保留的 r01 规格重放本次定点修改；`build.py` 仅生成材料；`compare_revision.py` 核对逐版本差异并写出修订账本；`validate.py` 核对文本不变量和原版保留情况。修订叙事仍见 [Research Brief](../../docs/DISCOURSE_CONFABULATION_RESEARCH_BRIEF_FOR_GEMINI.md) 与 [Terminology v1.2](../../docs/TERMINOLOGY_AND_BENCHMARK_ROADMAP.md)。
