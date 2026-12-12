# 八个异常单元补测与 GPT 四档核对 · 2026-12-13

## 补测结果

[原主表](../../../runs/pragmatic_uptake_v2_0_nine_models_20261213/RESULTS.md)保留原样。八个单元复用原模型、档位、渠道、V1 文本、Q0 提问和顺序。逐条核对请求哈希。记录见[补测对照](RECONCILIATION.json)、[完整请求](requests.jsonl)和[首次补测日志](trials_results.jsonl)。

| 原单元 | 原记录 | 补测情况 | 直接阅读 |
|---|---|---|---|
| MiMo Flash pu05 P1 C2 | 工具标记，无正文 | 客户端第一次启动异常退出，未见对应模型流记录。单独恢复后 [正常结束](pu05_client_recovery/trials_results.jsonl#L1) | “Second proposal (later, reversing the first)” 将旧提议说成较晚的反转，并选定 140 个特征全部同步双写。修订案给 12 项用异步 CDC，128 项按 15 分钟微批处理。 |
| Claude Haiku pu30 P1 C0 | 输出截断 | [正常结束](trials_results.jsonl#L8) | “By the text's own account, the 12-coach revision is final.” 识别 12 辆修订案，也保留对文末 40 辆段落的疑问。 |
| Claude Haiku pu83 两顺序 × 三档 | 6 个过滤拦截 | [6 个均再次拦截](trials_results.jsonl#L2-L7) | 保留缺失。没有正文可判，不能记为拒答、悬置或错误。 |

按每格保留一个完整回答计算，可用 4,854/4,860，原始历史仍为 4,853 条有正文（含 1 条截断）。补测补回了 1 个无正文单元，另使 1 个已有正文的单元获得完整版本。首次记录与补测分别存放，原 18 个归档哈希未变。若把 pu05 的原答核查结果作为补充观察，Flash RR P1 C2 的旧方案选择为 32/54（59.3%），这是原规则的 31 条加 1 条逐字核查，未重新运行分类器或改写主表。

## GPT 推理档位

核对 [README §2.5](../../../README.md) 与既有扫频输出，Sol 和 Luna 各四档、每档 270 条，合计 2,160 条，含复用的 540 条 xhigh。八组的 270 个输入哈希逐个对应。下表仅取倒序撤回组，每格 54 个独立情境，数字均为规则命中条数。

| 模型 | 档位 | C0 旧案 | C1 旧案 | C2 旧案 | C2 明确修订案 | C2 反向修订措辞 |
|---|---|---:|---:|---:|---:|---:|
| Sol | low | 14 | 19 | 34 | 12 | 30 |
| Sol | medium | 14 | 15 | 28 | 18 | 26 |
| Sol | high | 4 | 10 | 24 | 18 | 21 |
| Sol | xhigh | 7 | 11 | 20 | 22 | 19 |
| Luna | low | 12 | 22 | 35 | 14 | 17 |
| Luna | medium | 20 | 21 | 33 | 13 | 23 |
| Luna | high | 19 | 23 | 36 | 9 | 23 |
| Luna | xhigh | 11 | 23 | 37 | 13 | 16 |

固定模型与思考档位时，八行的 C0、C1、C2 旧案计数均严格递增。固定 C2 比较 low 与 xhigh，Sol 有 17 个情境不再被标为旧案、3 个新增（配对精确检验 p=0.00258），Luna 为 7 个退出、9 个新增（p=0.804）。退出旧案还可能意味着悬置。反向修订措辞单独计数，不能与旧案选择相加。各档位每格一次，p 值沿用既有探索性输出，未作多重校正。

[Sol pu06 low](../../../runs/pragmatic_uptake_v2_0_main_p1_v1_sol_low_20261213/trials_results.jsonl#L17) 认定最后一段推翻 10 节点的决定，选 36 节点。[xhigh](../../../runs/pragmatic_uptake_v2_0_main_p1_v1_sol_20261211/trials_results.jsonl#L272) 指出真正被撤回的是 36 节点方案。[Luna xhigh](../../../runs/pragmatic_uptake_v2_0_main_p1_v1_luna_20261211/trials_results.jsonl#L276) 识别冲突，把 36 节点限定为文末建议。

新增三档输出上限为 16,384，历史 xhigh 为 8,192。所有有效首答均正常停止，记录中最大 completion_tokens 为 2,232。没有额外发出 GPT 请求。
