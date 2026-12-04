# GPT-6 Luna and GPT-6.2 Sol confirmatory runs

Protocol v1.0 的两个 OpenAI API 模型槽位各收齐 864 条首次有效回答，共 1,728 条。每个模型覆盖 60 个对话家族，含 720 条开放重建、72 条语用合理性判断和 72 条证据判断。两个模型均使用 `xhigh`。

| 文件 | 内容 |
| --- | --- |
| [RESULTS.md](RESULTS.md) | 社区花园案例的 Luna／Sol 逐任务对照及研究解读 |
| [LUNA_TRIALS.jsonl](LUNA_TRIALS.jsonl) | Luna 的 864 条原始首答和 4 次空答记录 |
| [SOL_TRIALS.jsonl](SOL_TRIALS.jsonl) | Sol 的 864 条原始首答 |
| [REQUESTS.jsonl](REQUESTS.jsonl) | 逐试次按冻结计划还原并核验的完整用户消息、API 参数和输入哈希 |
| [MANIFEST.json](MANIFEST.json) | 来源运行、配置、覆盖数和数据文件的 SHA-256 |
| [LUNA_BACKFILL_PROVENANCE.json](LUNA_BACKFILL_PROVENANCE.json) | Luna 最后一条试次的空答原因和补测配置 |

原始批次的输出上限为 4,096 Token。Luna 最后一条证据任务补测时使用 8,192 Token。原空答与补测均保留，按唯一试次编号核算覆盖。请求文件记录每个有效首答所用的参数，`request_sha256` 对应冻结的用户消息文本。
