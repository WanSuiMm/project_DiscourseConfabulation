# 12 月 14 日三批补充回答

[清单与文件哈希](MANIFEST.json) · [450 条试次索引](index.jsonl) · [离线核对程序](verify.py) · [DeepSeek 版本依据](../../../docs/DEEPSEEK_VERSIONS.md)

90 个不同的用户消息各有四份直连回答和一份百炼北京复测回答。这里只计新增有效回答。主实验基线和此前的机制对照只通过 ID 引用。

| 索引中的 group | 输入 | 有效回答 | 查询原答 |
|---|---|---:|---|
| `rr_calm` | [平静开头](../../../benchmark/rr-calm-v1.0/stimuli.jsonl)，18 个场景 × 2 个开头，P1 | 144 | [Sol](../../../runs/rr_calm_v1_0_p1_v1_sol_xhigh_20261214/trials_results.jsonl) · [Luna](../../../runs/rr_calm_v1_0_p1_v1_luna_xhigh_20261214/trials_results.jsonl) · [Flash](runs/rr_calm_v1_0_p1_v1_deepseek_flash_max_20261214/trials_results.jsonl) · [Pro](runs/rr_calm_v1_0_p1_v1_deepseek_v4_pro_max_20261214/trials_results.jsonl) |
| `ud_p0_warn` | [正序材料](../../../benchmark/pragmatic-uptake-v2.0/splits/P0_CONTROL_270.jsonl)中的真欠定组加顺序提醒，18 个场景 × 3 个开头，P0 | 216 | [逐答文件](../../../runs/ud_p0_warn_review_20261214_r01/ANSWER_LABELS.jsonl)的 `answer` |
| `beijing_1017` | [百炼北京请求](../../../runs/ds1017_beijing_20261214_r01/requests.jsonl)，以上 36 + 54 个消息 | 90 | [逐答文件](../../../runs/flash1017_review_20261214_r01/ANSWER_LABELS.jsonl)的 `answer`，用 [ID 表](../../../runs/flash1017_review_20261214_r01/DECISIONS.tsv)关联试次 |

**版本须分开。** 直连的 90 条 `deepseek-flash` 按采集日期与研究者指定记作 Flash-1214，直连 Pro 记作 Pro-0813。直连别名不能逐条确认后端快照。百炼北京的 90 条均回显 `deepseek-v4.1-flash-1017`，保留独立的 `beijing_1017` 槽位和对应直连试次的 `reference_id`。同一消息的两份回答来自不同请求。保留历史槽位名称方便匹配，报告版本用 `model_version`。

**失败和补答。** UD 的 Pro 首批有 42 条有效回答、12 次 HTTP 402。后者未返回正文和用量。[重试记录](../../../runs/ud_p0_v2_order_warn_q0_20261214/deepseek_v4_pro/retries.jsonl)保留每个失败 ID 和同 ID 的有效补答。只把补答计入 216 条。Pro 的[采集清单](../../../runs/ud_p0_v2_order_warn_q0_20261214/deepseek_v4_pro/MANIFEST.json)对应续采阶段。

## 如何复核

在仓库根目录使用 Python 3 标准库。第一条只读核对公开文件。第二条通过标准输出给出逐试次的原答、还原的请求体、版本、配对键、用量和来源，可直接供下游程序读取。两个命令均不调用模型、不生成标注、不改动归档。

```sh
python -B published/mechanisms_20261214/supplements/verify.py
python -B published/mechanisms_20261214/supplements/verify.py --jsonl
```

1. 用 `trial_id` 定位索引行，按 `answer_path` 从仓库根目录打开文件，读取从 1 起算的第 `answer_line` 行。RR 读取 `raw_response`，另两批读取 `answer`。导出时三批均用 `raw_response`。逐字保留 JSON 解码后的字符串，包括原有换行与空白。保留推理用量数值，移除后台推理正文和服务商响应标识。
2. 用 `stimulus_id` 查材料。RR 把材料与 [Q0](../../../benchmark/rr-calm-v1.0/Q0.txt) 用两个 LF 连接。UD 按[提示文件](../../uptake_v2_20261214/mechanisms/prompts.json)中 `v2_order_warn_q0` 的前缀、材料、任务依次用两个 LF 连接。导出中的 `input_sha256`、`request_sha256`、`answer_sha256` 分别对材料、完整用户消息和可见原答的 UTF-8 字节计算。所有模型的同题消息还逐字对照北京请求中的唯一一条用户消息。
3. 直连请求体依据用户消息和原采集配置还原，未留存网络报文。GPT 请求 `xhigh`，RR 与 UD 的 `max_completion_tokens` 分别为 16,384 和 8,192。直连 DeepSeek 请求 `max`，`max_tokens` 为 16,384。北京复测保留完整 JSON 请求体和[调用记录](../../../runs/ds1017_beijing_20261214_r01/attempts.jsonl)，`payload_sha256` 覆盖按键排序的 UTF-8 JSON 与末尾一个 LF。请求配置不能证明服务端实际分配的推理预算。
4. 两个平静开头按 `(slot, family_id)` 配对，导出的 `baseline_trial_ids` 依次给出同场景 C0、C1、C2。UD 导出的 `baseline_trial_id`、`p1_baseline_trial_id`、`p1_warn_trial_id` 分别关联正序原版、倒序原版、倒序提醒。北京按 `reference_id` 回连直连 Flash。开头、模型和复测共享场景，450 为回答数。
5. `source_path` 与 `source_line` 指向采集原件。清单中的 `source_sha256` 记录原件哈希，`public_sha256` 记录对应公开文件哈希。部分原件只在研究档案中保留。持有完整原件时，增加 `--originals` 可在内存中重建索引和两份 RR DeepSeek 公开文件，并核对原始记录与公开原答。公开核验无需私有分包和原始响应封包，无法独立验算未公开文件的整文件哈希。
