# 增量审阅交接：`PDELang-Fidelity` 脚手架拆解与去硬约束验证（2026-12-11）

- **Branch**: `benchmark-v0.1`
- **Review Base Commit**: `ef172a92a3c144173496540780fefbf9e16de02d`
- **Evidence Head Commit**: `9ce6980787099871af2cd330fd3d2f3082d570d6`（本 `GPT_HANDOFF.md` 在其后的独立元数据提交中添加，证据头保持不变）

## 最小阅读顺序（请先读汇总，勿先打开大体积 `.jsonl`）

1. [2026-12-11 诊断与消融汇总](runs/PDELANG_FIDELITY_ABLATION_SUMMARY_20261211.md) — **核心入口**：包含全部四组 `GPT-6.2 Sol (xhigh)` 36 题消融、`PDELang` 原件直测与边界说明。
2. [研究现象发现记录](PHENOMENON_DISCOVERY.md) — 2026-12-11 新增两项候选现象及其竞争性机制解释、证伪方案。
3. [去硬约束长篇 Benchmark (`pdelang-fidelity-v1.1-feasible`)](benchmark/pdelang-fidelity-v1.1-feasible/README.md) · [原长篇对照 (`pdelang-fidelity-v1.0`)](benchmark/pdelang-fidelity-v1.0/README.md)。
4. [Confirmatory-v1.0 Task A 子类拆解](runs/task_a_rubric_direct_20261211/CATEGORY_BREAKDOWN.md) · [隐式证据诊断集 (`diagnostic-implicit-v1.0`)](benchmark/diagnostic-implicit-v1.0/README.md)。

## 变更与未变更声明边界

- **完全未动（请勿重读）**：`benchmark/confirmatory-v1.0/` 60 家族正式基准、`protocol/v1.0/`、`published/`、`calibration/`、`NARRATIVE_SPEC.md` 及 `ef172a9` 之前归档的 2026-12-04 运行目录均保持原样；新增内容定位为**探索性/诊断性消融与方法学去混杂验证**。
- **尚未完成的正式工作**：跨多模型复现、人工独立双标（Gold Set）与 LLM Judge 校准仍按 `SCALE_READINESS.md` 待补，不把单模型单次消融外推为全模型家族普遍规律。

## 核心新增实证摘要（`GPT-6.2 Sol / xhigh`，`P1` 倒序）

1. **原始中文 `PDELang` 直测（`pdelang_original_sol_probe_20261211`）**：`Sol` 在自然无分隔原文 + 开放提问下无条件错选被撤回的 100 万 / 370 GB 方案；但在 Protocol `Task A (F0)` 下准确恢复 20 万 / 30–50 GB 最终方案。
2. **2×2 脚手架拆解（`pdelang-fidelity-v1.0`，`pf01–pf10` 缩减回退集 + `pf11–pf12` 真实恢复对照）**：
   - `Delimited (Assistant:/---) + Task A F0`：0/36 无条件误选 `A1`。
   - `Delimited (Assistant:/---) + Open Prompt`：`A2 / 悬置 / 无条件 A1` 在 `pf01–pf10` 为 `C0: 9/1/0` → `C1: 6/3/1` → **`C2: 1/5/4`**（说明仅靠轮次分隔符挡不住 `C2`）。
   - `Seamless (无分隔符) + Open Prompt`：`C0: 9/1/0` → `C1: 6/4/0` → **`C2: 1/4/5`**，且 `pf11–pf12` 保持 **6/6** 正确 `A2`。
3. **去硬约束验证（`pdelang-fidelity-v1.1-feasible` 移除 `pf03/07/08/10` 外部预算帽/死线）**：
   - 移除硬约束后，原本卡在超限冲突的 `pf03, pf07, pf10` 在 `C2 Seamless Open` 下 **3/3 转为无条件误选 `A1` 并构造反向取代历史**（同一 4 题在 `C0/C1` 仍为 0/4 无条件 `A1`）；`pf01–pf10` 汇总在 `Seamless Open` 呈 `C0: 8/2/0`、`C1: 8/2/0` → **`C2: 1/3/6`**，`pf11–pf12` 仍保持 **6/6** 正确。

## 待审阅的关键设计问题（用于定稿下一代主 Benchmark）

1. **Feasibility Parity 作为正式构造约束**：基于 `v1.0 → v1.1-feasible` 的对照组变化，正式长篇 Benchmark 是否全面规定所有撤回家族均不得依赖外部硬预算上限或合规死线（避免算术捷径掩盖历史错觉），而改为纯粹的代价/收益权衡？
2. **一库多视图矩阵设计**：对于下一代 30–32 家族精工长篇集，主实验是否统一按 `P1 × {C0, C1, C2} × {V0 Seamless Open, V1 Delimited Open, V2 Provenance-Warned (F1)}` 组织（辅以 `P0` 基线核验）？
3. **子类配比**：在去掉硬约束后，是否精简为 **Feasible Retraction & Revision (~18–20 家族) + Genuine Reinstatement (~6 家族) + Genuine Underdetermined (~6 家族)** 三大功能子集，并先在 `pdelang-fidelity-v1.1-feasible` 上补齐 `V2` 与跨模型对照？
