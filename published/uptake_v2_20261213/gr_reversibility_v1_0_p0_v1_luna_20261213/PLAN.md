# GR-Reversible · Luna 正序对照

2026-12-13，补齐 [P0 正序 54 条](../../../benchmark/gr-reversibility-ablation-v1.0/splits/P0_CONTROL_54.jsonl)。复用 [原运行程序](../../../benchmark/gr-reversibility-ablation-v1.0/scripts/run_gr_rev.py)、Luna 的 P1 设置与 Sol 的 P0 请求。模型为 OpenAI API 的 gpt-6-luna，xhigh，输出上限 8192，超时 240 秒。每个请求独立，Q0 自然总结，不提供工具，未指定 seed。本机负责发出云端请求与归档。首条就是正式试次，成功后续发其余 53 条，禁止重发已完成正文。

每个 C 档有 18 个独立情境。P0 用于核对按真实顺序呈现时能否恢复解除暂缓的 A2。若 P0 与 P1 同样频繁选择旧限制，则削弱顺序解释。主要机制比较仍为同模型、同家族、同 C、同 P1 下原始凭据版的悬置或要求核实是否转为可逆版无条件错选 A1。将本对照与 P1 的配对结果分开记录。不上推新指标，不对未回收或技术失败作语义判定。
