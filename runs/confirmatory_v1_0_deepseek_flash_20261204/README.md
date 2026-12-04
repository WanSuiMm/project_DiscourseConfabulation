# DeepSeek V4.1 Flash confirmatory run

Protocol v1.0 的 DeepSeek 槽位已覆盖 60 个家族的 864 个唯一试次，包括 720 条开放重建、72 条语用合理性判断和 72 条证据判断。每个编号保留首次带正文的回答。

| 文件 | 内容 |
| --- | --- |
| [RESULTS.md](RESULTS.md) | 执行覆盖、渠道信息和社区花园案例的逐题结果 |
| [DEEPSEEK_TRIALS.jsonl](DEEPSEEK_TRIALS.jsonl) | 864 条原始首答 |
| [REQUESTS.jsonl](REQUESTS.jsonl) | 每个试次的完整用户消息、模型、渠道、请求配置和哈希 |
| [TECHNICAL_ATTEMPTS.jsonl](TECHNICAL_ATTEMPTS.jsonl) | 来源批次的 44 次空答或超时记录 |
| [BACKFILL_TRIALS.jsonl](BACKFILL_TRIALS.jsonl) | 用 8,192 Token 补测的 31 份原始首答，均包含在 864 条中 |
| [BACKFILL_PROVENANCE.json](BACKFILL_PROVENANCE.json) | 每条补测与此前 4,096 Token 触顶空答的对应关系 |
| [MANIFEST.json](MANIFEST.json) | 冻结计划 SHA-256、各渠道覆盖数和归档哈希 |

827 条 HTTP API 记录包含实际发出的 JSON 载荷。其余 37 条通过 OpenCode CLI 执行，归档提供从冻结材料核验的用户消息及模型参数，CLI 的线上载荷和 Token 上限未记录。补测的用户消息和输入哈希与原试次匹配，调整项为 4,096 到 8,192 的输出上限。
