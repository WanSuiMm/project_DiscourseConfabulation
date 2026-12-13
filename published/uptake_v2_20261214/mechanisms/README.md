# Pragmatic Uptake v2.0 机制对照原答

2026-12-14 发布 4 个模型在 90 个场景下的 **6,912 条新增回答**。这些对照复用主实验的 1,296 条不同基线。本次只发布原答与配对关系，不含机制实验的判读或效果估计。先看[数量与校验值](MANIFEST.json)和[按模型分列的 32 组条件](../../../runs/uptake_v2_inventory_20261213/MECHANISMS.tsv)，逐条复核时再读取 [answers.jsonl](answers.jsonl)。

| 模块 | 相对主实验的改动 | 顺序 | 新增回答 |
|---|---|---|---:|
| question | 分别要求说明演变并允许不确定、只要求说明演变、提醒可能存在冲突 | P1 | 3,240 |
| effort | GPT 的 low、medium、high 对照 xhigh，DeepSeek 的 low 对照 max | P1 | 2,160 |
| provenance | 在材料前提醒展示顺序可能不同于原对话顺序 | P1 | 1,080 |
| reversibility | 在 18 个恢复场景中改变解除暂缓的依据 | P0、P1 | 432 |

## 如何匹配主实验

每行的 `trial_id` 唯一。用 `baseline_trial_id` 关联主实验 `main/answers/*.jsonl` 的 `trial_id`，也可用 `(slot, base_stimulus)` 匹配主实验的 `(slot, stimulus)`。核对 `baseline_request_sha256` 与 `baseline_answer_sha256`。一个基线可对应多个条件。`base_family` 是配对场景，`opening` 是开头条件，`order` 为正序 P0 或倒序 P1。比较时按场景计独立单位。

`slot` 标记模型，`model_id` 和 `provider` 记录实际调用的模型与渠道。`arm` 标记具体干预，`effort` 和 `max_tokens` 记录推理强度与生成上限。`supplement_for` 标记 6 条有效补答的原失败原因。其中 1 条因截断将上限从 16,384 提至 32,768。失败尝试不计入回答总数。

## 如何还原请求

用 `stimulus` 查 [STIMULI.tsv](../../../runs/uptake_v2_inventory_20261213/STIMULI.tsv) 的 `packet`，按仓库根目录读取文件的原始 UTF-8 字节。用 `prompt` 查 [prompts.json](prompts.json)。将非空的 `prefix`、材料原文、`task` 依次以两个 LF 连接，保留原空白。`input_sha256`、`request_sha256` 和 `answer_sha256` 分别对应材料、拼接后的请求和 JSON 解码后的 `answer`，均按 UTF-8 计算。不同推理强度可以使用完全相同的请求。

从仓库根目录运行以下命令，可离线核对材料、请求、正文、基线引用的一致性及分组计数。仅使用 Python 标准库。维护者另可用 `--export` 从本地研究档案重建公开文件。

```sh
python -B published/uptake_v2_20261214/mechanisms/export.py
```
