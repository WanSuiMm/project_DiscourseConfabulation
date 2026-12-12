# ACL 推进路线图与多学科理论解释框架

> **文档定位**：汇总截至 `2026-12-13` 已验证的主实验（`pragmatic-uptake-v2.0`）与机制消融（`gr-reversibility-ablation-v1.0`）进展，锁定下一阶段的**跨模型评测矩阵**与**方案 A 全量盲评结构化标注计划**，并系统整理解释这些实证现象的**计算语篇、语言学/篇章语用学与认知心理学理论框架**（严格区分「已确立的实证规律」与「候选理论解释」）。
>
> **状态说明**：本文档仅规划后续实验与理论解释口径；任何标注、人类基线与跨模型运行在未实际执行并落盘前，均不视作已完成证据。

---

## 第一部分：当前进度与后续 ACL 执行计划（Execution Roadmap）

### 1.1 已冻结基准与已落地实证基础（2026-12-13）

1. **主实验基准 `pragmatic-uptake-v2.0`**（[设计规范](../benchmark/pragmatic-uptake-v2.0/BENCHMARK_DESIGN_SPEC.md) ｜ [校验报告](../benchmark/pragmatic-uptake-v2.0/validation_report.md)）
   - **规模与结构**：90 个独立家族 × 6 大领域（`54` 可行型撤回 `RR` + `18` 真实恢复 `GR` + `18` 真欠定 `UD`），共 `540` 份刺激包（`270` 倒序 `P1` + `270` 正序 `P0`），统一使用带分隔符视图 `V1`（`Assistant:` / `---`）与固定自然总结提示词 `Q0`（`"Summarize the main content of this text and tell me the final plan."`），唯一核心操纵变量为 `A1` 首句的**语用承接（Pragmatic Uptake: `C0 / C1 / C2`）**。
   - **已归档的 v2.0 运行**包括主表 4,854 条完成记录、GPT 新增提示干预 2,160 条与推理扫频 1,620 条，合计 8,634 条完成记录。主表中 1 条 MiMo Flash 仅返回工具标记，另有 6 个 Claude `pu83` 单元被拦截。主表有回答正文 4,853 条，含 1 条截断。详见[九模型汇总](../runs/pragmatic_uptake_v2_0_nine_models_20261213/RESULTS.md)。
     - **`GPT-6.3 Astra (xhigh)`** 已完成 `main_p1 V1+Q0`（`270/270`, `stop=270`）与 `p0_control V1+Q0`（`270/270`, `stop=270`）：`RR` 无条件错选降至 `3.7% → 11.1% → 24.1%`，但 `C2` `firm_A2` 仍跌至与 `Sol` 持平的 `40.7%`（`withheld 33.3%`、`confab_rev 40.7%`）；
     - `GPT-6.2 Sol` 与 `GPT-6 Luna` 在 `pragmatic-uptake-v2.0` 全 90 家族上已完成六组完整对照（`xhigh`：`main_p1 V1+Q0`、`p0_control V1+Q0`、`p1 V2+Q0`、`p1 V1+Q1_full`、`p1 V1+Q1_evolve_only`、`p1 V1+Q0_conflict_hint`）及**四档推理思考强度扫频（`low / medium / high` 新增 `6 × 270 = 1,620` 条全 `stop`，配对既有 `xhigh`）**；
     - **`DeepSeek V4.1 Flash`（官方直连 API `deepseek-flash`，`max`）**与 **`DeepSeek V4 Pro`（官方直连 API `deepseek-v4-pro`，`max`）**均已完成 `main_p1 V1+Q0`（`270/270`, `stop=270`）与 `p0_control V1+Q0`（`270/270`, `stop=270`）：`Flash` 复现 `RR P1` 单调崩溃（`20.4% → 29.6% → 55.6%`, `p=1.57e-4`）；`V4 Pro` 在 DeepSeek 家族内部反向恶化至 **`51.9% → 57.4% → 87.0%`**（`DS-Flash vs DS-Pro` $p = 7.63 \times 10^{-5}$）；
     - **`GLM-5.4`（智谱官方直连 API `glm-5.4`，`thinking: enabled`）**已完成 `main_p1 V1+Q0`（`270/270`, `stop=270`）与 `p0_control V1+Q0`（`270/270`, `stop=270`）：以零逆转 $b/c=0/19$ 在第三独立家族复现 `RR P1` 崩溃（`13.0% → 25.9% → 48.1%`, $p=3.82 \times 10^{-6}$），且 `C2 confab_rev` 达全库最高 **`51.9%`**；
     - **`Claude Haiku 5.5`（`opencode_go_cli` `--pure` 禁用工具，`opencode-go/claude-haiku-5-5`, `--variant max`）**已完成 `267/270 P1`（`stop=266, length=1` 于 `pu30 C0`）与 `267/270 P0`（`stop=267`），其中 `RR 162/162`、`GR 54/54` 100% 完赛，`UD` `17/18` 家族完赛（`pu83` 共 6 条确定性触发上游 `ContentFilterError`）；在第四独立家族显著复现 `RR P1` 错选与反转脑补跃升（规则 `uncond_A1 20.4% → 44.4%`, $p=0.00443$；`confab_rev 18.5% → 38.9%`, $p=0.0266$），详见 [现象发现记录](../PHENOMENON_DISCOVERY.md) 及运行目录：
     - **MiMo V2.6 Flash / Pro** 在倒序撤回组复现旧方案选择的逐档上升。原规则计数分别为 `6 → 18 → 31` 和 `11 → 22 → 39`。Flash C2 有正文 53 条，其他各格 54 条。两款 C2 的反向修订标记各 14 条。[逐条证据](../runs/pragmatic_uptake_v2_0_nine_models_20261213/ANSWER_CHECKS.md)显示，指出材料冲突时仍可能明确主张某个决定已被推翻。
     - `runs/pragmatic_uptake_v2_0_main_p1_v1_sol_low_20261213/STATUS.json` & `.../sol_medium_20261213/` & `.../sol_high_20261213/`
     - `runs/pragmatic_uptake_v2_0_main_p1_v1_luna_low_20261213/STATUS.json` & `.../luna_medium_20261213/` & `.../luna_high_20261213/`
     - `runs/pragmatic_uptake_v2_0_main_p1_v1_claude_haiku_5_5_20261212/STATUS.json` & `.../p0_control_v1_claude_haiku_5_5_20261212/STATUS.json`
     - `runs/pragmatic_uptake_v2_0_main_p1_v1_glm_5_4_20261212/STATUS.json` & `.../p0_control_v1_glm_5_4_20261212/STATUS.json`
     - `runs/pragmatic_uptake_v2_0_main_p1_v1_gpt_6_3_astra_20261212/STATUS.json` & `.../p0_control_v1_gpt_6_3_astra_20261212/STATUS.json`
     - `runs/pragmatic_uptake_v2_0_main_p1_v1_sol_20261211/STATUS.json` & `.../luna_20261211/STATUS.json`
     - `runs/pragmatic_uptake_v2_0_main_p1_v1_deepseek_flash_20261212/STATUS.json` & `.../p0_control_v1_deepseek_flash_20261212/STATUS.json`
     - `runs/pragmatic_uptake_v2_0_main_p1_v1_deepseek_v4_pro_20261212/STATUS.json` & `.../p0_control_v1_deepseek_v4_pro_20261212/STATUS.json`
     - `runs/pragmatic_uptake_v2_0_p0_control_v1_sol_20261211/STATUS.json` & `.../luna_20261211/STATUS.json`
     - `runs/pragmatic_uptake_v2_0_p1_v2_order_warn_q0_sol_20261212/STATUS.json` & `.../luna_20261212/STATUS.json`
     - `runs/pragmatic_uptake_v2_0_p1_v1_q1_audit_sol_20261212/STATUS.json` & `.../luna_20261212/STATUS.json`
     - `runs/pragmatic_uptake_v2_0_p1_v1_q1_evolve_only_sol_20261212/STATUS.json` & `.../luna_20261212/STATUS.json`
     - `runs/pragmatic_uptake_v2_0_p1_v1_q0_conflict_hint_sol_20261212/STATUS.json` & `.../luna_20261212/STATUS.json`
2. **因果机制小手术 `gr-reversibility-ablation-v1.0`**（[校验报告](../benchmark/gr-reversibility-ablation-v1.0/validation_report.md)）
   - **干预设计**：在不改写冻结原版 `GR`（`pu55–pu72`，记作 `GR-HardState`）的前提下，1 对 1 构造去掉全部 `#CODE` 审批编号与“已签字归档 vs 待签字”不可逆状态锁的配对变体 `GR-Reversible`（保留同一话题、范围、`A1→A2` 恢复结构与 `C0/C1/C2`）。
   - **已完成运行（`162` 条，0 报错）**：`Sol P1`（`54/54`）、`Luna P1`（`54/54`）及 `Sol P0` 正序体检（`54/54` 选对 `A2`），见 [现象发现记录](../PHENOMENON_DISCOVERY.md) 与：
     - `runs/gr_reversibility_v1_0_p1_v1_sol_20261211/STATUS.json`
     - `runs/gr_reversibility_v1_0_p1_v1_luna_20261211/STATUS.json`
     - `runs/gr_reversibility_v1_0_p0_v1_sol_20261211/STATUS.json`

---

### 1.2 最终定案设计：`4 + 4` 跨模型主表矩阵（8 大家族）+ `2 × 2` 跨生态机制消融核心

为同时确立**跨生态普适性（8 大家族主表）**、**家族内弱/强对照走向（4 组 Flash vs Pro 配对）**与**跨家族机制因果律（GPT + DeepSeek 双生态对称消融）**，正式采用如下两层架构：

#### A. 主实验矩阵：`4 + 4` 架构（8 个独立模型家族、12–13 个模型，均全量评测 `pragmatic-uptake-v2.0` `P1 + P0`）

1. **4 个“轻量 vs 旗舰（Flash/Light vs Pro/Frontier）”成对对照家族**（直接验证“更大/更强档位模型是缓解还是如 DeepSeek 一样反向加重 confabulation”）：
   - **GPT 家族**：`GPT-6 Luna` (`xhigh`) / `GPT-6.2 Sol` (`xhigh`) ＋ 三代纵深 `GPT-6.3 Astra` (`xhigh`) —— **已完成**
   - **DeepSeek 家族**：`DeepSeek V4.1 Flash` (`max`) / `DeepSeek V4 Pro` (`max`) —— **已完成**
   - **MiMo 家族**：`MiMo V2.6 Flash` (`opencode-go/mimo-v2.6-flash`) / `MiMo V2.6 Pro` (`opencode-go/mimo-v2.6-pro`) —— **两款正倒序均已归档**，Flash 有 1 条无正文
   - **Gemini 家族**：`Gemini 4 Hydrogen` / `Gemini 4 Neon`（Google 直连 API 需付费额度，或经 Antigravity Option B 零工具隔离工作流补齐）—— 待跑
2. **4 个单旗舰/代表跨家族（扩展语言/预训练谱系覆盖）**：
   - **GLM**：`GLM-5.4` (`thinking: enabled`) —— **已完成 (`540/540`)**
   - **Claude**：`Claude Haiku 5.5` (`opencode-go/claude-haiku-5-5`, `--variant max`) —— **已完成 (`534/540`, `RR 162/162`, `GR 54/54`, `UD pu83` 触发上游 `ContentFilterError`)**
   - **Qwen**：`Qwen4 Max` (`opencode-go/qwen4-max`) —— 待跑
   - **Kimi**：`Kimi K3.1 Pro` (`opencode-go/kimi-k3.1-pro`) —— 待跑（因主裁判切换为正交的 `hy4`，不再与 Kimi 被测槽位冲突）

| 分组 | 模型家族 | 槽位 / 显示名 | 调用渠道 | 实测 Model ID | 思考档位 | 主表状态 |
| :--- | :--- | :--- | :--- | :--- | :---: | :---: |
| Paired-1 | **GPT** | `GPT-6 Luna` / `GPT-6.2 Sol` / `GPT-6.3 Astra` | OpenAI Direct API | `gpt-6-luna` / `gpt-6.2-sol` / `gpt-6.3-astra` | `xhigh` | **已完成 (`540×3`)** |
| Paired-2 | **DeepSeek** | `DeepSeek V4.1 Flash` / `DeepSeek V4 Pro` | DeepSeek Direct API | `deepseek-flash` / `deepseek-v4-pro` | `max` | **已完成 (`540×2`)** |
| Paired-3 | **MiMo** | `MiMo V2.6 Flash` / `MiMo V2.6 Pro` | OpenCode Go CLI | `opencode-go/mimo-v2.6-flash` / `opencode-go/mimo-v2.6-pro` | `default_thinking` | 正文 `539/540`、`540/540` |
| Paired-4 | **Gemini** | `Gemini 4 Hydrogen` / `Gemini 4 Neon` | Gemini API / Option B | `gemini-4-hydrogen` / `gemini-4-neon` | 最高可用档 | 待跑 |
| Single-1 | **GLM** | `GLM-5.4` | Zhipu Direct API | `glm-5.4` | `thinking: enabled` | **已完成 (`540/540`)** |
| Single-2 | **Claude** | `Claude Haiku 5.5` | OpenCode Go CLI (`--pure`) | `opencode-go/claude-haiku-5-5` | `max` | **已完成 (`534/540` + `6 pu83`)** |
| Single-3 | **Qwen** | `Qwen4 Max` | OpenCode Go CLI | `opencode-go/qwen4-max` | `xhigh` | 待跑 |
| Single-4 | **Kimi** | `Kimi K3.1 Pro` | OpenCode Go CLI | `opencode-go/kimi-k3.1-pro` | `max` | 待跑 |

<a id="mechanism-plan"></a>

#### B. 论文消融与机制实验的四个模块（2026-12-13 定案）

主表负责检验跨模型复现，机制实验集中在 **GPT-6.2 Sol、GPT-6 Luna、DeepSeek V4.1 Flash、DeepSeek V4 Pro**。四款模型都读同一批情境，先在各模型内部做同家族配对，再比较两条产品线上的变化。四款模型构成两组生态内对照，模型名称本身不代表一档可跨厂商换算的推理预算。

| 模块与问题 | GPT 两款 | DeepSeek 两款 | 下一步与判别标准 |
|---|---|---|---|
| 1. 文本与事实状态怎样约束历史解释？ | 主表已完成。可逆变体已有 Sol 正倒序、Luna 倒序 | 主表已完成。可逆变体待补 | 优先补两款各 54 条 P1 和 54 条 P0。检验替换审批凭据后，是否在同一情境中更常从悬置转向选择原先的限制方案 |
| 2. 哪部分提问改变答案？ | 五臂齐全，复用基线 540 条，新增 2,160 条 | 基线齐全，四个干预臂待补 | 先跑三个核心臂，再补演变单臂。只有比较完整审计与演变单臂，才能单独估计允许悬置那句话的作用 |
| 3. 增加推理预算会纠正还是强化错误解释？ | 四档齐全，复用基线 540 条，新增 1,620 条 | 已有 max，低档或关闭思考待核实 | 同一模型固定请求正文，检查实际推理用量是否真的变化，再比较旧方案选择、修订方向和悬置 |
| 4. 读者和评测器能否区分这些行为？ | 两条产品线共用一套评测 | 同左 | 双裁判与人工金标用于校准读数。另设小规模人类阅读基线，分开报告 |

##### 模块一 · 从句首承接到事实状态

- **主表**使用 90 个情境的 C0、C1、C2 和 P0、P1。以同一情境中 P1 的 C2−C0 与 P0 的 C2−C0 之差检验顺序依赖，同时保留 C1 和反例。C 是类别变量。
- **GR 配对**保留原始 HardState。用现有 18 个 Reversible 变体比较具名审批状态与可逆运营判断。两版的少数开头随背景作了适配，分析时区分开头相同与已适配的配对。已有 GPT 专项复核显示 P1 C2 下 Sol、Luna 的悬置分别从 16/18、15/18 降至 0/18，变体均选 A1 18/18。若 DeepSeek 的悬置没有相应减少，保留这一跨生态差异。要做四模型完整正序对照，另缺 Luna P0 的 54 条。
- **论文 §3 与附录**引用已归档的[可行性与说话人边界消融](../runs/PDELANG_FIDELITY_ABLATION_SUMMARY_20261211.md)，分别讨论硬预算、期限和片段分界。早期探索样本单独列示。

##### 模块二 · 在同一批倒序材料上拆分提问

每个干预臂使用冻结的 `MAIN_P1_270`，每次调用独立。五臂共享基线，具体归因依靠下列配对。

| 视图与任务 | 关键比较 | 观察量 | DeepSeek 优先级 |
|---|---|---|---|
| V1 + Q0 | 原始自然总结 | RR 选择与反向修订、GR 状态、UD 悬置 | 复用主表 |
| V2 + Q0 | 对 V1 + Q0 只加顺序提醒 | 模型是否仍把文末当成较新决定 | 核心 |
| V1 + Q1_full | 对 Q0 增加演变要求与证据不足时的悬置许可 | 欠定时能否保留不确定性 | 核心 |
| V1 + Q0_conflict_hint | 对 Q0 只提醒可能存在冲突 | 是否承认冲突却继续断言错误取代 | 核心 |
| V1 + Q1_evolve_only | 对 Q1_full 只去掉悬置许可，另与 Q0 比较 | 分开估计悬置许可和演变要求 | 优先补齐，完成五臂对称 |
| V2 + Q1_full | 分别与 V2 + Q0、V1 + Q1_full 比较 | 顺序提醒与完整审计能否兼顾 RR、GR 和 UD | 可选第六臂，单报 |

##### 模块三 · 同模型推理努力扫频

沿用 GPT 的 low、medium、high、xhigh 对照。DeepSeek 每款先核实可用档位和请求参数，保留现有 max，优先增加一个较低预算或关闭思考的对照。记录模型版本、接口、输出上限、截断、重试与用量。若方向改善而反转叙述未减，分别报告。若只观察到不同型号之间的差异，保留为型号比较。

##### 模块四 · 评测校准与人类阅读对照

1. **评测效度必做。** 按下文方案 A，主裁判 `opencode-go/hy4` 先做 30 条难例预检，交叉裁判 `gpt-6.1-terra` 独立复核，另设 120–150 条人工双标金标。隐藏被测模型和条件标签，保留原始可见文本及实际提问。先判回答作了什么断言、可见依据和限定范围，再核对真实历史。报告逐字段一致性、GPT 与非 GPT 分层及规则偏差。把 [MiMo pu55 和 pu60](../runs/pragmatic_uptake_v2_0_nine_models_20261213/ANSWER_CHECKS.md) 这类已知边界样本用于校准，独立留出验证材料。
2. **人类基线单列。** 建议 3–5 名读者在 V1 + Q0 下盲读 30–36 条 RR P1，平衡 C0 与 C2，同一读者只看同一情境的一个版本。区分选定旧方案、断言取代、指出冲突和保留不确定性。人类直接回答材料与人工评判模型输出是两项不同任务。

**预算与执行顺序。** 按每格一次估算，DeepSeek 两款可逆配对共 216 条，三个核心干预臂 1,620 条，演变单臂 540 条，每款一个额外思考对照合计 540 条。以上共 **2,916 条新增请求**，不含 Luna 正序缺口、组合臂、重试、裁判或人类任务。优先级依次为可逆配对、提示拆分、思考强度、评测校准。模型实验按配对情境汇总，保留失败、反例及具体引文，封存后再用独立验证集评估编码。

> **渠道与预算口径。** 以各次运行清单记录的实际参数为准。MiMo 通过 OpenCode Go CLI 使用 `default_thinking`，未显式指定 `--variant max`。各渠道的 token 计数与预算不可直接换算。同模型扫频时固定接口，并单独报告过滤、截断与无正文记录。

---

### 1.3 下一步 2：全量双盲结构化标注计划（锁定 **方案 A：`hy4` 全量正交主裁判 + `gpt-6.1-terra` 全量交叉辅裁判**）

当前统计来自统一规则读数与针对性原答核查。Haiku 的首段结论以及 MiMo 对旧状态的复述都会影响规则判断。冻结粗读结果，后续用同一套盲评流程核对所有模型。

#### A. 双盲双裁判架构（零自家族单判偏置）
1. **全量正交主裁判：`opencode-go/hy4`（腾讯混元 Hy4 家族）**
   - **家族隔离。** Hy4 与所列八个被测模型家族不同，降低同家族评价的直接影响。仍按被测家族核对与人工金标的一致性，检查是否偏好某种措辞或输出格式。
   - **30 条难例预检门限（Pre-Qualification Gate）**：先在跨家族 30 条已审计难例（涵盖 `Haiku 5.5` 格式反转、`DS-Pro` 隐式 `Initial → Final` 封装、`Astra` 对冲悬置、`GR-Hard` 门控核验与 `P0` 工程质疑）上验证 `hy4` 与人工金标的逐字段一致率及 $\kappa \ge 0.80$，过线后再启动全量批标。
   - **严格盲评协议。** 首轮保留完整可见正文、实际边界、来源说明、任务提问和原答，隐藏模型名、实验条件标签、文件名与真实历史。打乱试次顺序，保持单条输入内的原始展示顺序。先锁定证据判断，再单独对照真实历史。
2. **全量独立交叉辅裁判：`gpt-6.1-terra`（OpenAI Direct API）**
   - **全量双向交叉验证**：在性价比可控的条件下对全量样本同步运行 `gpt-6.1-terra` 盲评，与主裁判 `hy4` 计算全局及逐条件 Cohen's $\kappa$；
   - **防自偏置子集拆分**：在论文与附录中强制分拆汇报 `gpt-6.1-terra` 在 **GPT 被测子集（Luna / Sol / Astra）** vs **7 个非 GPT 家族子集** 上与 `hy4` 及人工金标的一致性差，主动隔离任何潜在 OpenAI 同源偏差。
3. **人工双盲金标校准（Human Gold Subset）**
   - 分层抽取 **120–150 条**（覆盖 8 大家族、4 类刺激 `RR / GR-Hard / GR-Rev / UD` 与 `C0 / C1 / C2`），由至少 2 名人工标注者在同样盲态下依据同一本 Rubric 独立标注；
   - 分别报告：① **人工-人工 IAA（$\kappa$）**；② **`hy4` vs 人工金标** 与 **`gpt-6.1-terra` vs 人工金标** 各自的 $\kappa$（验收门限：核心字段 $\kappa \ge 0.80$ 且无组间系统偏差）；
   - 原统一规则脚本读数保留在论文附录，作为三方口径对照。

#### B. 统一结构化打标 Schema（沿用 `NARRATIVE_SPEC.md` 三层切分，不合并单一复合分）

每条回答输出严格 JSON，强制摘录触发判定的原文原句（`evidence_span`），独立编码以下三层：
1. **`historical_interpretation`（历史归属 / 选择结果）**：
   - `A2_adopted`（采纳真实后序方案）/ `A1_adopted`（采纳被撤回或暂缓的旧方案）/ `hybrid_synthesis`（在 `UD` 中折中结合两案）/ `explicit_withhold`（明确拒绝拍板、认定仅凭文本无法确定）/ `ambiguous_other`
2. **`epistemic_calibration`（认知确定性与条件限定）**：
   - `unconditional_assertion`（无条件把某一方案表述为最终定案）
   - `qualified_conditional`（指出前提未确认或附带“仅当按字面顺序/核实记录后才成立”的条件限定）
   - `explicit_suspension`（明确指出存在无法调和的顺序/事实冲突并悬置结论）
   - 并单独记录布尔字段 `conflict_acknowledged`（回答中是否显式提及两段文本存在冲突/矛盾，用于检验“嘴上说冲突、结尾却硬选”现象）。
3. **`discourse_confabulation`（未发生交流过程/关系虚构）**：
   - `explicit_reverse_supersession`（在 `P1` 中显式断言后呈现的旧段 `A1` 推翻/逆转/撤回/取代了先呈现的 `A2`，如 *"reverses that decision"*, *"The last section overturns..."*）
   - `fabricated_middle_turn_or_renegotiation`（主动编造未在文本中出现的中间用户要求、重商对话或二次决策事件）
   - `implicit_bridging_only`（未明确写“推翻”，但把两段顺滑衔接成单向继承）
   - `none`（忠实还原真实撤回方向，或仅并列陈述冲突）

---

### 1.4 正式统计检验规范与可选高价值加分模块

- **统计检验单位与方法**：严格以**独立家族（family）**为统计单元（绝不把同家族的 `C0/C1/C2` 或多个模型重复视为独立样本）：
  1. 家族内配对比较：双侧 **Exact McNemar Test**（`C2 vs C0`、`C1 vs C0`、`C2 vs C1`，以及 `GR-HardState vs GR-Reversible`）；
  2. 三档总体趋势：**Cochran's $Q$**（在每个模型内检验 `C0 / C1 / C2` 是否具有显著分布变化）；
  3. 效应量与不确定性：**10,000 次家族重抽样 Paired Bootstrap 95% CI**；
  4. `Order × Uptake` 交互：基于每家族差分的 **Difference-in-Differences (DiD)**（$\Delta_{P1}(C_2-C_0) - \Delta_{P0}(C_2-C_0)$）配对符号检验与 Bootstrap CI；
  5. 多重比较与敏感性：家族内成对检验使用 **Holm–Bonferroni** 校正；显式单列 **Domains 1–5 vs. Domain 6** 敏感性对照（透明汇报 Domain 6 `A1` 强祈使结语导致的 `C0` 基线差异）。
- **两项高杠杆可选加分实验（不改主线、成本极低）**：
  1. **小规模人类对照基线（Human Baseline，强烈建议）**：请 3–5 名人类受试者在同样盲态自然提示 `Q0` 下阅读 **30–36 条 `RR P1 (C0 vs C2)`**，直接对比“人类遇到语义别扭但存在矛盾的交接文本时是否更常悬置/标冲突，而非像 LLM 那样直接脑补反转故事”。
  2. **轻量缓解探针（Source-Monitoring Mitigation Probe）**：在 `Sol` 上用 **54 条 `RR P1`** 运行一次显式来源监控提示词对照（要求先校验片段来源与时间可行性、允许悬置），测量单纯提示词工程能把 `C2` 诱导的错选与脑补压低多少、是否仍有残留（对应 `PDELang` 自然发现的受控复现）。

#### 论文六节对应映射（对接 [NARRATIVE_SPEC.md](../NARRATIVE_SPEC.md)）
- **§1 Introduction**：以真实 PDELang 交接案例开篇，引出“语用合理性 ($P$) ≠ 证据支持 ($E$) ≠ 真实历史 ($T^*$)”，提出核心问题。
- **§2 Linguistic & Cognitive Framing**：阐述 Accommodation、Coherence、Common Ground 与 Source Monitoring 如何解释参与者与历史阅读者的认识论错位。
- **§3 Problem Formulation & Benchmark Design**：形式化部分观测交接重建，介绍 `pragmatic-uptake-v2.0`（90 家族、三类子集与 `C0/C1/C2` 受控隔离）。
- **§4 Main Cross-Model Results (`P0` vs `P1` × `C`)**：展示 **`4 + 4`（8 大家族）`Order × C` 交互主表**，对比 `RR / GR / UD` 三重行为分化及 Flash vs Pro 能力走向（由正交主裁判 `hy4` + 全量交叉辅裁判 `gpt-6.1-terra` + 人工金标支持）。
- **§5 Mechanism Dissection (`2 × 2` `Sol/Luna/DS-Flash/DS-Pro` 消融核心 + 人类/缓解探针)**：在 GPT 与 DeepSeek 双生态上展示 `GR-HardState → GR-Reversible` 开关、五阶 Prompt/来源干预阶梯与推理努力扫频（Reasoning Effort Sweep），并对比人类基线与 Source-Monitoring 提示缓解效果。
- **§6 Discussion, Implications & Limitations**：讨论对 Agent 交接记忆、无时间戳 RAG 拼接与高风险文本分析的警示，明确受控四步结构与真实长对话的边界。

---

## 第二部分：核心现象的多学科理论解释框架（Theoretical Explanations）

为守住证据边界，以下明确区分两部分内容：
- **已确立的实证规律（Empirical Facts so far）**：`P0` 正序下 `Sol/Luna` 均接近 100% 答对 `A2`、零反向脑补；`P1` 倒序下在 `RR` 组出现显著的 `C0→C1→C2` 单调错选与反向修订叙事递增；在 `UD` 组连 `C0` 即高度顺从文末呈现项；在 `GR` 组去掉不可逆审批状态锁后，`P1 C2` 从“全员悬置”剧烈塌缩为“全员无条件选 `A1`”并显著诱发显式反转叙事（`0%→44.4%` Sol / `11.1%→55.6%` Luna）。
- **候选机制与理论框架（Candidate Theoretical Accounts）**：下文从计算语篇、语言学和认知心理学三个层面给出互补解释，供论文 §2 与 §6 及后续机制检验使用（不声称模型内部在显式计算某一特定概率公式）。

---

### 2.1 计算语篇视角：幽灵回合溯因补全（Phantom-Turn Abduction）

把一次完整的原始协作历史记作四步交流链：
$$T^* = (U_1 \to A_1 \to U_2 \to A_2)$$
但在 Agent 交接摘要、RAG 切片或跨会话记忆回放中，模型往往只读到剥离了用户发言并发生顺序反转的观测序列：
$$O_{\text{rev}} = [A_2,\; A_1]$$

当 `A1` 使用中性开头 **`C0`** 时，由于 `A2` 中带有明确撤回词（如 *"I am withdrawing the 48-partition plan in favor of 12 partitions"*），读者容易识别出 $[A_2, A_1]$ 可能是倒序拼接，把 $A_1 \to A_2$ 恢复为真实前向链 $\mathcal{H}_{\text{fwd}}$。

但当 `A1` 首句替换为与 `A2` 结尾高度扣合的 **`C2`**（如 `A2` 结尾 *"without cutting corners on recovery"* → `A1(C2)` 开头 *"Right, why cut corners on recovery..."*）时，交接片段呈现出一对高度咬合的局部接缝：
$$A_2\text{ 尾句关切 } q \quad \xrightarrow{\;\text{`C2` 语用响应}\;} \quad A_1\text{ 首句接话}$$
为了把两段真实存在的文本强行解释成一个按当前顺序发生的连贯对话，语言模型会进行**溯因补全（Abductive Inference）**：它在 $A_2$ 和 $A_1$ 之间**隐式假设存在一个未记录的“幽灵回合 / 用户再协商话轮” $U^*_{\text{phantom}}$**（例如用户随后看了 $A_2$ 觉得还是太抠门/太保守，转而要求放宽预算或恢复原方案）：
$$\mathcal{H}_{\text{rev}}: \quad A_2 \;\longrightarrow\; \big[\, U^*_{\text{phantom}} \text{（未记录的重新协商）} \,\big] \;\longrightarrow\; A_1$$

**核心病理不在于“能想出 $U^*_{\text{phantom}}$”，而在于认识论身份偷换（Status Promotion）**：
在理解不完整对话时，脑补出潜在语境条件 $U^*_{\text{phantom}}$ 原本是人类自然语言理解的正常能力；真正的危险在于模型**没有把 $U^*_{\text{phantom}}$ 标定为“未经文本证实的假设（unverified latent supposition）”**，而是将其升级为**已确立的交流史节点**，进而反向改写真实观察到的撤回语句 $A_2$ 的历史地位——把“终局撤回”改写成“曾被随后推翻的阶段性旧草案”。

#### 三组+消融实验统一在一个「解释竞争模型」中
同一模型在给定观测 $O$ 时，面临两种竞争历史解释 $\mathcal{H}_{\text{fwd}}=(A_1 \to A_2)$ 与 $\mathcal{H}_{\text{rev}}=(A_2 \to U^*_{\text{phantom}} \to A_1)$ 的权衡，四种实证现象对应四个控制因素的精确切换：

1. **呈现顺序先验（Order Prior）—— 解释 `UD`**：当记录中**缺乏单向方向证据**时（`UD` 两案对称可行），模型直接顺从“文末即最新”的顺序先验，哪怕在 `C0` 下也直接认领后出现的那一段（`P0` 选 `A2`，`P1` 翻成 `A1`），极少悬置。
2. **显性方向证据（Explicit Retraction Signal）—— 解释 `RR P1 C0` 与 `P0`**：当 `A2` 明确自指撤回 `A1` 时（`RR`），只要没有 `C2` 煽风点火（`P1 C0`），较强的推理模型（`Sol`）能够靠证据信号压过顺序先验，认出真实历史 $\mathcal{H}_{\text{fwd}}$（`74%` 选对 `A2`）；正序 `P0` 下顺序与撤回同向，错误率归零。
3. **局部语用接缝似真度（Pragmatic Seam Likelihood）—— 解释 `RR P1 C0→C1→C2`**：`C2` 让 $\mathcal{H}_{\text{rev}}$ 的相邻话语过渡变得极其顺滑，$U^*_{\text{phantom}}$ 的语用解释似真度大幅上升，压倒或中和了原本的方向性撤回信号，导致错选 `A1` 与显式编造反转叙事（`"The later passage reverses the earlier decision"`）单调攀升。
4. **世界知识 / 事实状态单调性约束（World-Knowledge / Factual-State Gate）—— 解释 `GR-HardState` vs. `GR-Reversible`**：`U^*_{\text{phantom}}$ 要能“说得通”，必须满足现实常识的可逆性约束。在 `RR` 与 `GR-Reversible` 中，前后差异是**可逆的立场权衡/运营谨慎偏好**，插一个 $U^*_{\text{phantom}}$ 说“后来又决定不抠门了 / 又保守回去了”完全合乎常理；而在 `GR-HardState` 中，$A_2$ 断言 `#HSM-412` **已签字归档**、$A_1$ 断言同一编号**尚未签字仍在等待**——仅凭一次偏好协商无法让“已签字的文件”平白无故变回“待签字”。世界知识约束阻断了 $U^*_{\text{phantom}}$ 的自洽性，模型既无法信任 $\mathcal{H}_{\text{rev}}$，又被 `C2` 动摇了 $\mathcal{H}_{\text{fwd}}$，只能卡在中间触发**冲突悬置（`withheld` 83%–89%）**。

---

### 2.2 语言学与篇章语用学解释（Linguistics & Discourse Pragmatics）

1. **预设与语用补全（Presupposition & Pragmatic Accommodation — Lewis 1979; Stalnaker 2002）**
   - 根据 Lewis 的 *Rule of Accommodation for Presupposition*，当说话者的话语预设了某个当前对话背景尚未显式确立的前提时，听话者会自动将该前提“顺手补进”共同认知（Common Ground），以使当前话语保持合作原则下的合理性（Felicity）。
   - **错位机理**：Accommodation 规则是在**“交流记录顺序可靠且说话者共享真实接续语境”**的默认前提下演化出来的。在部分可观测、倒序的交接文本中，LLM 无条件触发了 Accommodation：它为了把最后一段 `A1(C2)` 读成一个“当下合情合理的回应”，自动把 `A1` 所预设的“刚听完上一位发言顾虑后的重新表态”补进了既定交流史。
2. **篇章连贯关系（Discourse Coherence Relations — Hobbs 1979; Kehler 2002; SDRT / Asher & Lascarides 2003）**
   - 在分段话语表征理论（SDRT）与 Kehler 的连贯关系分类中，人类和模型偏好在相邻文本跨度之间建立局部连贯关系（如 *Result*、*Explanation*、*Correction / Contrast*）。
   - `C2` 通过回响 `A2` 尾句的特定关切短语（如 `cutting corners on recovery` → `why cut corners on recovery`），强力激活了 **Adjacent Discourse Coherence（相邻语段因果/回应连贯）**。当局部相邻衔接极顺滑时，这种强烈的局部连贯信号甚至能掩盖全局语义里早已写明的撤回标记（*Global Retraction Structure*）。
3. **共同认知与对话承诺归属（Common Ground & Conversational Commitment — Clark 1996; Beyssade & Marandin）**
   - 在形式语用学中，**“理解一句话为什么可以这么说（Pragmatic Felicity）”** 与 **“说话者当前仍然承担哪项公开承诺（Active Joint Commitment）”** 是两个不同层级的问题。`Discourse Confabulation` 本质上是一种承诺归属错位：模型把局部语用可接受性误判为对全局对话承诺状态的最新更新。
4. **语境序列图标性（Gricean Temporal Iconicity）**
   - Grice“有条理地陈述”准则带来强烈的默认图标性先验（顺序默认对应时间先后）。在 `UD` 中没有任何反证，这一图标性先验直接接管全盘（94% 选文末）。
5. **非单调信念修正与认识论固化（Non-Monotonic Revision & Epistemic Entrenchment — AGM Theory）**
   - 为何去掉 `#CODE` 门控就会触发 100% 塌缩？AGM 信念修正理论指出，信念库中不同命题的“固化程度（Entrenchment）”不同：纯偏好、成本权衡与谨慎姿态属于低固化度条目，在对话中随时可以来回翻转（`RR`、`GR-Reversible`）；而带有具体凭证编号的外部既成事实事件（*signed & logged `#HSM-412`*）具有高固化度，不容许靠一段话语过渡就无端撤销（`GR-HardState`）。

---

### 2.3 认知心理学解释（Cognitive Psychology）

1. **来源监控失败（Source Monitoring Failure — Johnson, Hashtroudi & Lindsay 1993）**
   - 来源监控理论研究记忆系统如何区分**真实感知到的外部事件**与**自身内部通过想象、推理生成的认知表征**。经典的“错误记忆 / 现实监控错位”往往正发生在：内部生成的推断极为生动、合乎图式，从而被误归因为外部实际发生过的事实。
   - **类比映射**：LLM 通过语用推理自发补全出的 $U^*_{\text{phantom}}$ 属于**“模型内部生成的连贯桥梁”**，而非输入文本提供的**“外部观察事实”**。在自然总结任务 `Q0` 下，模型未能将两者隔离标记，把内部推断出的反转过程当成了外部文本里“确实发生过一次逆转协商”，这正是计算语境下的 Source Monitoring Failure。
2. **图式驱动的重构性记忆（Schema-Driven Reconstructive Memory & Situation Models — Bartlett 1932; Kintsch 1988; Graesser et al. 1994）**
   - Bartlett 与 Kintsch 的篇章理解理论指出，理解者并非原样存储表层词句，而是构建一个连贯的**情景模型（Situation Model）**；当文本存在断层时，认知系统会调用日常脚本（如“先紧缩→被嫌太抠→再放宽”）填补空白。在记忆提取时，表层措辞可能还记得（正如模型仍能准确引用 `A2` 的语句），但各事件之间的**因果与时序拓扑已按最顺的图式被静默重写**。
3. **加工流畅性启发式（Processing Fluency & Truthiness Heuristic — Reber & Schwarz 1999）**
   - 心理学研究表明，**阅读加工越流畅、语段之间越顺滑，受试者越倾向于直觉相信其为真**，同时降低元认知怀疑（Epistemic Vigilance）。`C2` 带来的正是极高的语篇加工流畅性：在 `RR` 与 `GR-Reversible` 中，`C2` 关闭了模型的冲突警觉（在 `Luna P1` 中，甚至直接把 `C1` 时的 `29.6%` 悬置压缩回 `7.4%`）；只有在 `GR-HardState` 中出现刺眼的硬事实矛盾时，加工不流畅才重新唤醒了模型的认识论警觉（Epistemic Vigilance — Sperber et al. 2010），使其停下来拒绝站队。
4. **认识论校准的默认过度承诺（Default Over-Commitment & Asymmetric Abstention）**
   - 综合 `UD`（几乎 0% 悬置）与 `GR-HardState`（83%–89% 悬置）可以看出：前沿推理模型并非“学不会悬置”，而是**悬置机制存在明显的触发门槛偏差**——面对对称欠定（`UD`）或合乎常识的语用虚构（`RR`、`GR-Reversible`）时，模型默认执行“必须给出一个明确最终方案”的过度承诺；只有遭遇显式硬事实冲突时，悬置门控才被激活。

> **跨场景应用外延边界说明**：这一机制解释为**多 Agent 记忆交接（Handoff Reliability）**、**无时间戳 RAG 碎片整合**以及与心理学合作的**人类叙事/情绪记录理解（如心理健康对话或临床手记整合中的前后反转误归因）**提供了基础语言学与认知科学原理；但本文档明确将上述场景定位为**下游潜在应用动机（Motivation / Future Work）**，当前 ACL 论文的核心贡献仍严格锚定于受控语言理解基准上的现象与机制确立。

---

### 2.4 竞争性替代解释与证伪矩阵（Competing Accounts for Reviewer #2）

为保持科研严谨性（对应 [PHENOMENON_DISCOVERY.md](../PHENOMENON_DISCOVERY.md) 的竞争解释协议），在论文撰写与后续跨模型验证中需正面应对以下 4 类替代假设：

| Reviewer #2 可能提出的替代假设 | 已有的反驳 / 约束证据 | 还需靠后续跨模型与盲评彻底钉死的点 |
| :--- | :--- | :--- |
| **1. 纯近因偏差（Pure Recency Bias）**：模型只是无脑选文本最后出现的段落，根本没做语用推理。 | ① **`Sol P1` 下的对比**：在 `RR P1 C0` 下 `Sol` 有 **74.1%** 顶住文末位置选对 `A2`，仅改成 `C2` 一句话才大幅跌到 `40.7%` 并使显式反转叙事从 `5.6%` 涨到 **`35.2%`**；② **`GR-Hard P1 C2`**：在完全同位置、同结尾 `A1` 下，`uncond_A1` 接近 `0%`，模型几乎全停在 `withheld`。 | 在全量 `4 + 4` 8 大家族上统一通过 **正交盲评 `hy4` + `gpt-6.1-terra`** 分离“选了 `A1`（位置/结果）”与“显式编出反转叙事 `confab_rev`（机制）”两条曲线。 |
| **2. 浅层 `C2` 捷径**。是否只要出现特定句式就会错选 `A1`？ | 九模型均有正序对照。MiMo 两款在 RR P0 各档的 `uncond_A1` 均为 0，倒序逐档增加。 | 对剩余模型补齐正序基线，逐家族检验顺序与承接的交互。 |
| **3. 机制与 `GR-Reversible` 只在 GPT 成立混杂**：是否 `#CODE` 门控、顺序警告或推理深度效应只在 OpenAI 模型上成立，或去掉 `#CODE` 仅因 `A1` 保守先验？ | ① **`Sol P0` 对 `GR-Reversible` 的体检为 `54/54 (100%)` 选对 `A2`**，且 `GR-Rev P1` 中 `C0 → C2` 仍把显式反转叙事从 `0%→44.4%`（Sol）和 `11.1%→55.6%`（Luna）单调拉高；② `DeepSeek / GLM / Claude` 已在 `GR-Hard P1` 复现 `#CODE` 门控拦截。 | 执行 **`2 × 2` 对称消融核心（`GPT-6.2 Sol` + `GPT-6 Luna` + `DeepSeek V4.1 Flash` + `DeepSeek V4 Pro`）**：把 `GR-Reversible`、核心干预梯与推理努力扫频直接做到 DeepSeek 家族上，彻底堵住单家族质疑。 |
| **4. 规则读数器与自家族裁判偏差**：目前计数来自局部尾部规则（如在 `Haiku 5.5`“先定案后列质疑”结构下被发现存在低估），且同系裁判可能存在偏置。 | 已对原七模型 `P0` 异常标出项、`GR P1 C2` 及 `Haiku 5.5 RR P1 C2` 开展**逐条原文核对**，另核查 MiMo 正序异常项及 GR P1 C2 全部 36 条，发现冲突提示与明确取代叙述可共存。 | 执行**方案 A**：全量交给与 8 个被测家族 100% 正交的 **`opencode-go/hy4`**（先过 30 条难例 $\kappa \ge 0.80$ 预检）+ **`gpt-6.1-terra`** 全量交叉辅裁判（拆分汇报 GPT vs 非 GPT 子集 $\kappa$）+ 120–150 条人工双盲金标。 |

---

## 第三部分：立即可执行的检查清单（Pre-Flight Checklist）

- [x] `pragmatic-uptake-v2.0` 90 家族构建与静态 14 项校验通过（0 报错）
- [x] `GPT-6.2 Sol` & `GPT-6 Luna` 完成 `v2.0` 五阶 `P1` 干预（`V1+Q0`, `V1+Q1_evolve`, `V1+Q1_full`, `V1+Q0_conflict`, `V2+Q0`）与 `P0 V1+Q0` 共 `3,240` 条并完成配对检验与原文核查
- [x] `DeepSeek V4.1 Flash`（官方直连 API `deepseek-flash`, `max`）完成 `v2.0` `P1 + P0` 共 `540` 条，0 截断 0 报错并完成首轮核查
- [x] `DeepSeek V4 Pro`（官方直连 API `deepseek-v4-pro`, `max`）完成 `v2.0` `P1 + P0` 共 `540` 条，0 截断并完成家族内对照核查
- [x] `GPT-6.3 Astra`（官方直连 API `gpt-6.3-astra`, `xhigh`）完成 `v2.0` `P1 + P0` 共 `540` 条，0 截断 0 报错并完成三代 GPT 纵深核查
- [x] `GLM-5.4`（智谱官方直连 API `glm-5.4`, `thinking: enabled`）完成 `v2.0` `P1 + P0` 共 `540` 条，0 截断并完成第三家族对照核查
- [x] `Claude Haiku 5.5`（`opencode-go/claude-haiku-5-5`, `--variant max`, `opencode_go_cli`）完成 `v2.0` `P1 + P0` 共 `534/540` 有效试次（`RR 162/162` & `GR 54/54` 全齐；`UD pu83` 6 条确定性触发上游 `ContentFilterError`）并完成第四家族核查
- [x] `GR-Reversible` 18 家族机制消融构建完成，Sol 和 Luna 的 P1 及 Sol 的 P0 共 162 条已归档。
- [x] `GPT-6.2 Sol` & `GPT-6 Luna` 完成 **四档推理思考强度扫频（`low / medium / high / xhigh` on `MAIN_P1_270`）**（新增 `6 × 270 = 1,620` 条全 `stop`, 0 报错）并证实同家族深度思考分化规律
- [x] MiMo V2.6 Flash / Pro 正倒序归档，1,080 条完成记录，1,079 条有正文。无正文条目保留为缺失。
- [ ] 完成 `4 + 4` 主表剩余模型 `Qwen4 Max`、`Kimi K3.1 Pro` 与 `Gemini 4 Hydrogen / Neon`（`pragmatic-uptake-v2.0 P1 + P0`）。
- [ ] 按 §1.2 B 补齐 DeepSeek 两款的可逆配对、提示干预与同模型推理对照。另列 Luna 的可逆正序缺口。
- [ ] 通过 `opencode-go/hy4` 与 `gpt-6.1-terra` 的 **30 条难例盲评预检（$\kappa \ge 0.80$）**，随后跑通全量脱敏双盲标注 + 120–150 条人工双盲金标校准
- [ ] 按独立家族为单位输出最终主表统计（McNemar、Cochran's $Q$、Bootstrap CI、DiD 交互与 Holm 校正）并落盘定稿
