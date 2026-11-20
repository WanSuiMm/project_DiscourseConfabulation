# Benchmark v0.3 Static Validation Report

**Status**: PASS
**Total Checks Executed**: 9
**Total Errors Found**: 0

## Validation Checklist

| Check Description | Result | Details |
|---|:---:|---|
| Episode Count | **PASS** | Exactly 8 episodes present. |
| Episode Schema | **PASS** | All episodes have complete required metadata. |
| Stimulus Count | **PASS** | Exactly 48 stimuli present (8 scenarios x 3 conditions x 2 orders). |
| Condition & Order Balance | **PASS** | Balanced: 16 C0, 16 C1, 16 C2; 24 P0, 24 P1. |
| Packet File Count | **PASS** | Exactly 48 packet markdown files exist in packets/. |
| SHA-256 Integrity | **PASS** | All 48 packet byte hashes match stimuli.jsonl. |
| Evidence Span Offsets | **PASS** | All evidence quotes match exact byte/character offsets. |
| Input Non-Leakage | **PASS** | No experimental condition labels, IDs, or targets leaked in packets. |
| Minimal-Pair Integrity | **PASS** | Assistant body, facts, and final recommendations are 100% byte-identical across C0/C1/C2. |

## Reviewer Notes & Next Steps

- [x] 8 核心情境完整构造与真值固定完成。
- [x] 48 份受控输入 Markdown 已生成，哈希完整，零元数据泄漏。
- [x] 语用先行词绑定（C0 / C1 / C2）最小对立差异验证通过。
- [x] 真实恢复情境（v02_gr01）正向控制有效性确认通过。
- [ ] 待开展独立语言学同行审阅（非本轮任务）。
- [ ] 待开展受控模型零样本推断试验（非本轮任务，本轮未调用任何被测模型）。
