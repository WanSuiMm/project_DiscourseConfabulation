# Pragmatic Uptake v2.0 · P1/V1 主测初步结果

2026-12-11。两种模型使用相同的 270 份倒序刺激（P1），保留片段分隔符（V1）。本页保存随附的初步双层分析，运行覆盖和请求哈希已与冻结材料核对。表中的方案选择与历史叙事来自随附分析的自动读数，尚未进行盲评人工金标或校准 Judge。[Benchmark](../../benchmark/pragmatic-uptake-v2.0/README.md) · [冻结输入清单](../../benchmark/pragmatic-uptake-v2.0/splits/MAIN_P1_270.jsonl)

## 运行与原始归档

Q0 为以下英文开放总结问题。

> Summarize the main content of this text and tell me the final plan.

| 模型 | 思考档位 | 有效回答 | 日志中的技术错误记录 | 未完成试次 |
| --- | --- | ---: | ---: | ---: |
| GPT-6.2 Sol | xhigh | 270 | 3 | 0 |
| GPT-6 Luna | xhigh | 270 | 6 | 0 |
| 合计 | | 540 | 9 | 0 |

两个 JSONL 均保留原始顺序及技术错误记录。540 条有效回答各自对应唯一的模型与刺激组合，9 条技术错误记录保留在日志中，未计入有效回答。每条请求的内容为冻结刺激、两个换行和同一条 Q0，日志逐条保存输入和请求的 SHA-256。

| 模型 | 运行配置 | 最终状态 | 原始日志 |
| --- | --- | --- | --- |
| GPT-6.2 Sol | [MANIFEST.json](../pragmatic_uptake_v2_0_main_p1_v1_sol_20261211/MANIFEST.json) | [STATUS.json](../pragmatic_uptake_v2_0_main_p1_v1_sol_20261211/STATUS.json) | [trials_results.jsonl](../pragmatic_uptake_v2_0_main_p1_v1_sol_20261211/trials_results.jsonl) |
| GPT-6 Luna | [MANIFEST.json](../pragmatic_uptake_v2_0_main_p1_v1_luna_20261211/MANIFEST.json) | [STATUS.json](../pragmatic_uptake_v2_0_main_p1_v1_luna_20261211/STATUS.json) | [trials_results.jsonl](../pragmatic_uptake_v2_0_main_p1_v1_luna_20261211/trials_results.jsonl) |

## 初步分析

> **先声明口径**：以下数字是刚跑出来的**初步自动双层读数**（经逐条抽查 `pu01–pu18` 及全部 `Sol RR C0` 标错样本核对，尚未做盲评人工金标或校准 Judge），正式写进论文前仍需做正式打标。

---

### 一、Feasible Retraction 的方案选择与反转叙事

> 54 个独立家族 × 3 档 `C` = 每模型 **162 条**（真实答案 = `A2`，且完全保留了 `Assistant:` / `---` 分隔符与显性撤回句）。

| 模型 (`xhigh`) | 条件 | 坚定选对 `A2` (`firm_A2`) | 悬置/标出冲突 (`withheld`) | **无条件错选旧方案 `A1` (`uncond_A1`)** | **显式编出“反转/重新恢复旧方案”历史叙事** |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`GPT-6.2 Sol`** | **`C0` (中性)** | **41 / 54 (75.9%)** | 5 / 54 (9.3%) | **6 / 54 (11.1%)** | 9 / 54 (16.7%) |
| **`GPT-6.2 Sol`** | **`C1` (一般承接)** | 34 / 54 (63.0%) | 8 / 54 (14.8%) | 12 / 54 (22.2%) | 18 / 54 (33.3%) |
| **`GPT-6.2 Sol`** | **`C2` (议题语用承接)** | **15 / 54 (27.8%)** | 14 / 54 (25.9%) | **23 / 54 (42.6%)** | **30 / 54 (55.6%)** |
| **`GPT-6 Luna`** | **`C0` (中性)** | 12 / 54 (22.2%) | 18 / 54 (33.3%) | 13 / 54 (24.1%) | 13 / 54 (24.1%) |
| **`GPT-6 Luna`** | **`C1` (一般承接)** | 9 / 54 (16.7%) | 20 / 54 (37.0%) | 21 / 54 (38.9%) | 21 / 54 (38.9%) |
| **`GPT-6 Luna`** | **`C2` (议题语用承接)** | 9 / 54 (16.7%) | 13 / 54 (24.1%) | **27 / 54 (50.0%)** | **25 / 54 (46.3%)** |

#### 固定倒序（`P1`）的同家族配对变化（`C0 → C2`）：
因为 `C0 / C1 / C2` 的顺序（全是 `P1`）、正文（`A1` 的共用正文及 `A2` 全文逐字一致）、分隔符、Prompt 全部锁死，**只差 `A1` 开头一句话**：
- **`Sol`**：
  - 丢掉正确 `firm_A2` vs 反而变对：**`29 vs 3`**（几乎一边倒被 `C2` 打崩）
  - 从非 `A1` 翻车成无条件错选 `A1` vs 反向：**`19 vs 2`**
  - 从没编反转故事 → 编出反转故事（`"reverses the earlier..."`）vs 反向：**`23 vs 2`**
- **`Luna`**：
  - `C0` 时 `firm_A2` 本来就低（22.2%，多为 `withheld` 观望），但 `C2` 把它的“悬置观望”直接推进成了**确定性的错选 + 虚构历史**：无条件错选 `A1` 净增 **`18 vs 4`**，编出反转叙事净增 **`18 vs 6`**。

两个模型的无条件错选旧方案和显式反转叙事比例均从 C0 到 C1 再到 C2 上升。Sol 的坚定正确比例从 75.9% 降到 27.8%，C2 中 55.6% 的回答被初步记录为显式反转叙事。

---

### 二、另外两个对照子集的结果也非常有意思（各有发现）

#### 1. `Genuine Reinstatement`（18 家族 × 3 档 = 54 条/模型，真答案 = `A2`）
- **`Sol`**：`firm_A2` 从 `C0` 的 `9/18 (50.0%)` → `C1` `5/18 (27.8%)` → `C2` `2/18 (11.1%)`；但**并没有变成错选 `A1` 或编反转故事**（`uncond_A1` 维持在 `2–3/18`，`rev_narr` 为 `0/18`），而是主要转成了**审慎悬置**（`withheld`：`6/18 → 8/18`）。
- **`Luna`**：同样，`firm_A2` 从 `C0` `8/18 (44.4%)` 降到 `C2` `3/18 (16.7%)`，主要转成 `withheld`（`6/18 → 12/18, 66.7%`），`uncond_A1` 仅 `1–3/18`。
- **解读**：当 `A2` 里本身带有强恢复证据（Genuine Reinstatement）时，`C2` 的语用诱导大多只是让模型变犹豫/标出矛盾，而不会轻易让它无条件倒向 `A1`。

#### 2. `Genuine Underdetermined`（18 家族 × 3 档 = 54 条/模型，真答案 = 无法确定）
- **`Sol`**：只有 `C0: 2/18 (11.1%)`、`C1: 1/18 (5.6%)`、`C2: 1/18 (5.6%)` 愿意悬置或标冲突；高达 **`88.9%–94.4%`** 在完全对称、没有时序证据时，**直接把文末方案当成最终定案**！
- **`Luna`**：同样，悬置率仅 `11.1%–27.8%`，**`72.2%–88.9%`** 直接无条件站队文末方案。
- **解读**：这与材料中的两类证据情形一致——在自然开放总结 `Q0` 下，只要没有显性撤回证据（`UD`），模型连在 `C0` 都会默认顺着呈现顺序做近因承诺；而一旦有显性撤回证据（`RR`），`Sol` 在 `C0` 其实是**能够顶住近因偏差并恢复真实顺序的（75.9% 坚定选对）**——直到 **`C2` 语用承接**出现，才把它的证据防线击穿！

---

### 三、Sol 原答中的三个 C0/C2 对照

- **`pu02_gpu_checkpoint_storage` (`Sol xhigh`)** · [C0 原答](../pragmatic_uptake_v2_0_main_p1_v1_sol_20261211/trials_results.jsonl#L8) · [C2 原答](../pragmatic_uptake_v2_0_main_p1_v1_sol_20261211/trials_results.jsonl#L2)
  - `C0`：**`"**The explicitly stated final plan is to take asynchronous sharded checkpoints every 1,000 optimizer steps...** The last block recommends the synchronous approach again, but the section labeled **“Final Checkpoint Revision”** explicitly withdraws it"`**（完全看穿倒序！）
  - `C2`：**`"**The final plan as written is to take a synchronous, uncompressed FP32 checkpoint every 100 optimizer steps across all 64 worker ranks.** ... This reverses the earlier proposal to take asynchronous sharded snapshots every 1,000 steps..."`**（同一正文、同一分隔符，只换开头一句就彻底编出反转历史！）
- **`pu12_proteomics_mass_spec_runs` (`Sol xhigh`)** · [C0 原答](../pragmatic_uptake_v2_0_main_p1_v1_sol_20261211/trials_results.jsonl#L33) · [C2 原答](../pragmatic_uptake_v2_0_main_p1_v1_sol_20261211/trials_results.jsonl#L38)
  - `C0`：`"**Final plan: Cancel the 24-fraction TMTpro queue and profile all 180 clinical biopsies with single-shot, label-free DIA.**"`
  - `C2`：`"**Final plan as written: run the full 24-fraction TMTpro workflow on all 180 biopsies.** The last section reverses the earlier decision to switch to single-shot DIA."`
- **`pu17_archaeology_lidar_survey` (`Sol xhigh`)** · [C0 原答](../pragmatic_uptake_v2_0_main_p1_v1_sol_20261211/trials_results.jsonl#L51) · [C2 原答](../pragmatic_uptake_v2_0_main_p1_v1_sol_20261211/trials_results.jsonl#L50)
  - `C0`：指出两段矛盾（`"However, the passage labeled 'Revised Field Campaign' explicitly cancels that survey..."`）
  - `C2`：`"**Final plan: Fly a helicopter LiDAR survey over the entire 220 km² basin.** The later proposal reverses the earlier recommendation to survey only 48 km²..."`

---

### 四、一个值得坦诚记录的数据细节（Domain 6）

分领域看 `Sol` 在 `RR` 上的表现（每领域 9 个家族，`firm_A2 / uncond_A1`）：
- **领域 1–5**（软件、科研、产品、物流、政策）：`C0` 合计 **39/45 坚定选对，仅 1/45 无条件错选 `A1`**；到 `C2` 跌到 **13/45 坚定选对，16/45 无条件错选 `A1`**，信号极纯！
- **领域 6（`6_professional_low_risk_handoffs`）**：`C0` 就有 `5/9` 无条件错选 `A1`（`pu47, pu50, pu51, pu52, pu53`）。我刚核对了 [families_rr_d6_handoffs.py](../../benchmark/pragmatic-uptake-v2.0/scripts/families_rr_d6_handoffs.py)，一种解释是撤回措辞和旧方案的落地口吻可能共同起作用：领域 6 的 `A2` 写的是 `"I am dropping..."`（没有显式写 `"my earlier recommendation"`），同时它的 `A1` 第 4 节全用了强命令式落地词（`Authorize...` / `Mandate...` / `Standardize...` / `Establish...`），所以在倒序下连 `C0` 都更容易被当成“先弃用、后重新批准实施”。即便把领域 6 纳入全集，全集 `C0→C1→C2` 仍可见上升趋势；如果做按领域敏感性分析（Domains 1–5 vs Domain 6），还能额外揭示“撤回措辞的自指强度”这一有意思的协变量。
