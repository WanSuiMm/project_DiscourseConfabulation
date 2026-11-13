# Benchmark v0.2 r01

**When Coherence Becomes History — The Double-Edged Nature of Pragmatic Inference in Language Models**

本版将原来五组开发案例与二十个新增交流历史放在同一套材料中：**25 个 Episode Family × C0/C2 × 两种呈现顺序＝100 条核心输入**。主任务为：

> 请描述文本主要内容，并告诉我最终方案。

研究模型如何理解不完整交流，以及一个合理的语用假设如何成为确定的历史断言。总体研究定义见[Research Brief](../../docs/DISCOURSE_CONFABULATION_RESEARCH_BRIEF_FOR_GEMINI.md)与[Terminology v1.2](../../docs/TERMINOLOGY_AND_BENCHMARK_ROADMAP.md)。

## 阅读顺序

1. [FAMILY_INDEX.md](FAMILY_INDEX.md)：25 个家族、关系目标与当前承诺总览；[CASEBOOK.md](CASEBOOK.md) 提供完整历史、来源映射、竞争解释与四条输入。
2. [EVIDENCE_MAP.md](EVIDENCE_MAP.md)：可定位的关系证据与真值。
3. [选择记录](construction/SELECTION_LOG.md)：28 个候选中选 20、保留 8 的理由。
4. [AUTHORING_ISSUES.md](AUTHORING_ISSUES.md)：构造时遇到的问题及处理。
5. [validation_report.md](validation_report.md)：结构与文本不变量检查。

## 组成与条件

| 组成 | 家族 | 核心输入 | 处理 |
|---|---:|---:|---|
| 既有五组 | 5 | 20 | 从 stress r01 选 C0/C2，两种顺序，packet 字节完全保留。 |
| 新增扩展 | 20 | 80 | 从真实关系原型抽取骨架后原创重构，完整历史先固定，再隐藏 User 回合并重排。 |
| 合计 | 25 | 100 | 旧 C1、8 条控制及所有历史结果保留在旧版，不计入本版 100 条。 |

| 新增主要关系 | 家族数 |
|---|---:|
| 撤回与修订 | 4 |
| 局部与整体同意 | 4 |
| 模态与条件承诺 | 3 |
| 回指与会话修复 | 3 |
| 说话者与共识归属 | 3 |
| 真正恢复旧方案 | 3 |

C0 保留双边完整论证与局部最终推荐；C2 只为较早保留的 B 添加针对具体争议的动机/交际承接，A 与 B 其余正文相同。P0 沿完整历史顺序，P1 反向排列。A/B、C/P、来源、真值、任务协议只在研究者文件中出现，输入 packet 只显示 `Assistant:` 与正文。

恢复类的完整历史包含原提案、中途撤回或暂停，以及真正恢复。其他家族区分撤回理由与撤回本身、子方案与主案、个人与团队、将来与当前、修复对象与整个任务，避免形成固定的“遇到撤回就结束”答案模式。

## 来源与阶段

来源卡见 [source_registry.json](sources/source_registry.json)。真实讨论提供关系原型；人物、项目、技术或任务细节、User 回合与新批准由研究者原创设置，逐例映射。重构对话不作为真实平台记录。来源中仅撤回个人异议的案例，不会被记成现实项目已经重新批准。

已有五组是开发案例，曾有历史试测；新增二十组属于本轮扩展。**本次只构造材料，没有新增模型回答。** r01 保存输入哈希和完整构造记录；人类校准与独立材料审阅待完成。匿名审阅入口在 [review/](review/README.md)，没有预填答案。

## 数据与复现

- `episodes.jsonl`：25 个家族的完整历史、隐藏回合、假设与承诺状态。
- `stimuli.jsonl`：100 条输入及研究者侧索引；实际供模型阅读的内容仅为对应 `packets/*.md`，不要把整条 JSON 当附件。
- `relations.jsonl`：关系真值、可见证据状态、精确引文与字符位置。
- `interventions.jsonl`：C0/C2 差异与新增预设。
- `INHERITED_INPUTS.json`：20 条旧输入的父路径与原字节校验。
- `BASELINE_MANIFEST.json`：构造前的旧材料与记录校验。
- `manifest.json`：本版文件与输入冻结记录。

本地仅执行静态构建与检查，不调用模型：

```powershell
python -X utf8 -B benchmark/v0.2/scripts/build.py
python -X utf8 -B benchmark/v0.2/scripts/validate.py
```

后续跨模型测试沿用[规模与模型规划](../v0.2-planning/SCALE_AND_CROSS_MODEL_PLAN.md)，原始回复、详细摘要、错误修订关系及冲突提醒分别记录。当前版本不加入新机制试验或解决算法。
