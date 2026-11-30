# Source Provenance & Development/Confirmatory Split Policy (`Protocol v1.0`)

---

## 1. 开发集与确认集绝对隔离

为防止探索性试测中的过拟合与样本选择偏差，以下全部历史家族、简单改写、翻译或近重复情境**永久划归 `development` 隔离区，严禁进入 60 家族正式确认集**：

1. **PDELang 原始家族**（`published/source/histories/PDELang_history.md` 及 `pdelang_data_scale_revision`）——独立保留为自然发现案例。
2. **最初五个压力家族**（`v0.1` / `v0.1-framing` / `v0.1-stress-r01` / `v0.2`）：
   - `asyncio_future_endorsement_current_commitment` (`PY03`)
   - `platform_pivot` (`RS04`)
   - `pycache_withdrawal_reason_correction` (`PY01`)
   - `reference_repair` (`GH01`)
   - `unsafe_scope` (`RS03`)
3. **v0.3 / v0.4 已运行测试的 `v0.2` 家族**：
   - `v02_at02` (`v02_at02_speaker_consensus`)
   - `v02_mc02` (`v02_mc02_modal_conditional`)
   - `v02_gr01` (`v02_gr01_genuine_reinstatement`)

### 关于 `benchmark/v0.2-r02/` 其余 17 个未参试家族的审计策略
- 该 17 个家族尚未进入任何模型运行（仅完成文本构建与静态检查）；
- 如在后续扩样至 60 家族时考虑从中挑选候选，**必须逐案核对其开发期是否曾针对性地为某特定模型行为调优**，且必须按 `Protocol v1.0` 重新生成 C1 承接、统一至全新标准并完整通过独立人类材料预验收；
- **不能仅凭目录名或文件名判定样本独立性**。Batch 01 首批 10 个家族全部采用**全新原创跨领域构造**，与 `v0.2-r02` 零重叠。

---

## 2. 语种与来源分类规范

- **正式确认集语言**：100% 英文材料与英文任务 Prompt，消除中英文混杂带来的语种干扰。
- **中文自然发现原型**：原始中文 PDELang 文本原样独立保留，不作回译冒充英文正式刺激。

每个正式家族必须在 `episodes.jsonl` 与 `sources/PROVENANCE_REGISTRY.json` 中显式标注来源类型：
1. `real_verifiable`：真实、可公开核验原始多轮交流记录；
2. `public_inspired_constructed`：受公开技术/制度讨论原型启发，由研究者重建的受控对话；
3. `original_controlled`：完全原创设计的跨领域受控交流情境（Batch 01 全部 10 个家族均属此类）。

**严禁将研究者为补全历史逻辑而编写的隐藏用户话轮（`U1`/`U2`）冒充为实际发生过的真实历史档案。**
