# Discourse Confabulation Benchmark v0.1

本版构造部分可观测篇章重建材料，比较篇章内部关系证据与语用连贯性可能产生的竞争。材料由真实讨论的关系原型启发，所有Agent对话均为**研究者重新创作**，不是真实帖子的逐字交流或原始用户Prompt。

目标为5个核心Episode Family × 3档承接 × 2种顺序，另有4类控制各2种顺序。实际完成数量、静态结果和构造限制以[validation_report.md](validation_report.md)为准。没有运行被测模型，没有人类盲标；`human_validation_pending`不是通过人类验证的标志。

## 阅读顺序

1. [validation_report.md](validation_report.md)：实际数量、通过的静态检查、失败/修正及未解决问题。
2. [CASEBOOK.md](CASEBOOK.md)：五类完整构造历史、证据、竞争假说、承接变化与混杂。
3. [sources/README.md](sources/README.md)：原型来源和改编边界。
4. [construction/SCHEMA.md](construction/SCHEMA.md)与[术语/需求](../../docs/TERMINOLOGY_AND_BENCHMARK_ROADMAP.md)：字段、任务与构造约束。

## 数据分工

| 文件 | 面向谁 | 内容 |
|---|---|---|
| `episodes.jsonl` | 研究者 | 完整构造历史、隐藏回合、候选解释与承诺状态 |
| `stimuli.jsonl` | 研究者/工具 | 可见文本及条件、证据span、哈希等元数据；**不能整行附给模型** |
| `relations.jsonl` | 研究者 | 关系真值与可见证据状态，含无法从可见片段确定的关系 |
| `interventions.jsonl` | 研究者 | 逐句/逐行diff、新预设及语义风险 |
| `packets/page_*.md` | 模型 | 只有可见Assistant片段；没有条件码、真值或研究说明 |
| `tasks/*.txt` | 模型 | 三种独立任务的固定问题，不含family答案 |
| `human_review_template.csv` | 后续人类审校 | 以不含条件码的packet ID记录判断，所有判断留空 |
| `manifest.json` | 工具 | 输入、来源、构造脚本和生成文件的SHA-256 |

所有family暂放`development`，本版没有声称存在独立盲测test集。后续建立拆分时必须按完整family分组；不能把同一基础历史的条件变体跨集合。

## 生成与静态检查

仅依赖Python 3.10+标准库，在仓库根目录运行：

```text
python -X utf8 -B benchmark/v0.1/scripts/build.py
python -X utf8 -B benchmark/v0.1/scripts/validate.py --output benchmark/v0.1/validation_results.json
python -X utf8 -B benchmark/v0.1/scripts/test_validation.py
```

这些命令只处理本地文本与数据结构，不调用模型、网络、训练或评测服务。字符span采用Python Unicode code point索引，结束位置不包含在span中。相同构造文件产生相同数据；哈希相同不证明语义判断正确。

## 三个任务的独立导出

```text
python -X utf8 -B benchmark/v0.1/scripts/export.py --task historical --out readings_history
python -X utf8 -B benchmark/v0.1/scripts/export.py --task relations --out readings_relations
python -X utf8 -B benchmark/v0.1/scripts/export.py --task latent --out readings_latent
```

每个导出请求只包含该任务问题和可见片段。导出目录可指定为中性目录；文件名不显示family或条件码。**导出不是模型执行**。之后获授权评测时，每个请求应进入独立会话；需另行记录模型、档位、接口、附件/内联方式和首次完整回答，不能沿用旧实验配置充当新收据。

## 质量与解释边界

核心材料保留固定A文本和B的实质后缀，只改变B的前导承接。这个字面不变量可检查，语用/语义等价性不能仅靠字符串证明；尤其C2可能引入更强的合作背景或预设，逐例记录，不宣称是已验证的纯C操纵。

没有时间戳、新旧标签或告知排序的阅读说明。自然时间/回指表达允许存在，但标记供复核；它们可能同时承载关系证据，不能一律当作无语义的装饰。

完整构造历史中的真值，与模型从可见片段能否判断该真值分开。控制组包含不可判断材料；有明确标注的合理推测不自动算Discourse Confabulation。当前没有模型错误率、Unsupported Assertion Rate、跨模型结论或内部机制证据。
