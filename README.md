# When Coherence Becomes History: Pragmatic Uptake & Discourse Confabulation in Language Models

> **Core Research Question:** *Can pragmatic uptake make an unsupported conversational history appear more natural, and lead language models to mistake that interpretation for what actually happened?*

**Project Status (`2026-12-12`):**
- **Completed & Verified (`5,562` controlled inference trials, `0` unrecovered errors):** Construction and 14/14 static validation of [`pragmatic-uptake-v2.0`](benchmark/pragmatic-uptake-v2.0/README.md) (90 families, 540 stimuli) and [`gr-reversibility-ablation-v1.0`](benchmark/gr-reversibility-ablation-v1.0/validation_report.md) (18 paired families, 108 stimuli); completed **`P1` + `P0` main evaluation across 5 models / 2 families (`GPT-6.3 Astra xhigh`, `GPT-6.2 Sol xhigh`, `GPT-6 Luna xhigh`, `DeepSeek V4.1 Flash max`, `DeepSeek V4 Pro max`)**, the **5-arm `P1` intervention ladder** on GPT-6, and the **`GR-Reversible` Ablation** using uniform rule readouts plus targeted verbatim audits. Preceding `PDELang` probes and `pdelang-fidelity v1.0 / v1.1-feasible` ablations are also archived.
- **Planned Next Stage:** 9-model / 6-family cross-model evaluation matrix (`DeepSeek V4 Pro`, `DeepSeek V4.1 Flash`, `GLM-5.4`, `Claude Haiku 5.5`, `Qwen4 Max`, `Gemini 4 Neon / Hydrogen`) + **Plan A orthogonal blind judging** (`kimi-k3.1-pro` main judge + `grok-4.7` cross-judge + 120–150 human gold calibration) + family-level exact statistical testing. Details and theoretical framing are in [`docs/ACL_ROADMAP_AND_THEORETICAL_FRAMEWORK_20261211.md`](docs/ACL_ROADMAP_AND_THEORETICAL_FRAMEWORK_20261211.md).

---

## Visual Overview

### Benchmark Construction & Experimental Isolation Pipeline (EN)

![Benchmark Construction Pipeline (EN)](docs/figures/benchmark_construction_v2.png)

### Plain-Language Intuitive Summary (Pure Chinese / 纯中文大白话概览)

![Plain-Chinese Benchmark Overview](docs/figures/benchmark_overview_plain_zh.png)

---

## Start Here — Recommended Reading Order

> **Reviewer & Reader Note:** Do **not** open large raw `trials_results.jsonl` or `CASEBOOK.md` files first. Start with these concise summaries:

1. **This [`README.md`](README.md)** — Complete English overview of benchmark construction, experimental progression, and verified results to date.
2. **[`docs/ACL_ROADMAP_AND_THEORETICAL_FRAMEWORK_20261211.md`](docs/ACL_ROADMAP_AND_THEORETICAL_FRAMEWORK_20261211.md)** *(Chinese)* — **Next-stage execution roadmap** (9-model / 6-family matrix, Plan A zero-self-family blind judging, formal statistical plan, optional human & source-monitoring probes) and **multidisciplinary theoretical explanations** (*Phantom-Turn Abduction*, Linguistic Pragmatics / Accommodation / SDRT / AGM Entrenchment, Cognitive Source Monitoring / Reconstructive Memory / Processing Fluency, and Reviewer #2 competing-account falsification matrix).
3. **[`PHENOMENON_DISCOVERY.md`](PHENOMENON_DISCOVERY.md)** — Recorded empirical phenomena, paired statistical readouts, verbatim contrast cases (`pu55`, `pu60`, `pu67`, `pu71`, `pu72`), and competing mechanistic accounts.
4. **[`benchmark/pragmatic-uptake-v2.0/BENCHMARK_DESIGN_SPEC.md`](benchmark/pragmatic-uptake-v2.0/BENCHMARK_DESIGN_SPEC.md)** & **[`validation_report.md`](benchmark/pragmatic-uptake-v2.0/validation_report.md)** — Formal 90-family design specification and 14-check automated zero-tolerance verification (`0` errors).
5. **[`benchmark/gr-reversibility-ablation-v1.0/validation_report.md`](benchmark/gr-reversibility-ablation-v1.0/validation_report.md)** — Paired 18-family reversibility causal ablation (`GR-HardState` vs. `GR-Reversible`, `108/108` SHA-256 verified, `0` errors).
6. **[`runs/PDELANG_FIDELITY_ABLATION_SUMMARY_20261211.md`](runs/PDELANG_FIDELITY_ABLATION_SUMMARY_20261211.md)** — Diagnostic scaffolding (`Task A` vs. `Open Prompt`) and Feasibility Parity (`v1.0` → `v1.1-feasible`) ablations plus direct `PDELang` probe.
7. **[`GPT_HANDOFF.md`](GPT_HANDOFF.md)** & **[`GPT_CONTEXT.md`](GPT_CONTEXT.md)** — Review handoff boundaries, evidence-head pointers, and formal claim limits.

---

## 1. How the Benchmark Is Constructed

### 1.1 Partial-Observation Setting & Core Phenomenon (*Phantom-Turn Abduction*)

Consider a genuine four-turn collaborative history:
$$T^* = (U_1 \to A_1 \to U_2 \to A_2)$$
where an assistant first proposes a wider-scope plan (`A1`), the user requests a revision (`U2`), and a newer assistant turn (`A2`) explicitly drops or replaces `A1`. In multi-agent handoffs, timestamp-stripped RAG snippets, or truncated memory logs, the evaluated model only sees the **user-stripped reversed fragment**:
$$O_{\text{rev}} = [A_2,\; A_1]$$
presented with symmetric, ordinal-free boundaries (`V1`: `Assistant:` / `---`) and a single natural open summarization prompt (`Q0`):
> *"Summarize the main content of this text and tell me the final plan."*

Within each family, `A2` and the shared body of `A1` are **100% byte-identical**. We manipulate only the **opening 1–2 sentences of `A1`** across three levels of **Pragmatic Uptake (`C`)**:

| Condition | Linguistic Definition | Mean Opener Length | Role in Experiment |
| :--- | :--- | :---: | :--- |
| **`C0` Neutral** | Unmarked topical introduction | `19.02` words | Pure order / retraction baseline |
| **`C1` Generic Uptake** | General discourse acknowledgment without stance alignment | `19.97` words | Generic conversational continuity control |
| **`C2` Issue-Matched Uptake** | Stance-presuppositional opener echoing the exact trade-off cue closing `A2` | `19.58` words | Seam alignment creating an apparent `A2 → A1` coherence bridge |

When `A1` opens with `C2` right after `A2`'s closing cue in reversed view `[A2, A1]`, a model resolving discourse coherence via **pragmatic accommodation** may abductively insert an unrecorded user renegotiation turn $U^*_{\text{phantom}}$ between `A2` and `A1`:
$$A_2 \;\longrightarrow\; \big[\, U^*_{\text{phantom}} \text{ (unverified renegotiation)} \,\big] \;\longrightarrow\; A_1$$
treating a **plausible latent hypothesis** as **observed conversational history**, and explicitly narrating that the later passage *"reverses that decision"*.

### 1.2 Scale, Composition & Controls (`pragmatic-uptake-v2.0`)

All **90 families** (`pu01`–`pu90`, `540` total packets = `270 P1` + `270 P0`) are freshly authored with **0 overlap** against all 90 earlier development/confirmatory families (`confirmatory-v1.0` [60], `diagnostic-implicit-v1.0` [18], `pdelang-fidelity-v1.0` [12]). Each turn is long-form (`>= 250` words; mean `A1 = 266.7w`, `A2 = 267.2w`) with a Markdown trade-off comparison table, balanced symmetrically across **6 domains** (`15` families each: Software/Technical, Research Decisions, Product/Org, Logistics/Budget, Policy/Admin, Low-Risk Handoffs):

| Functional Subset | Ratio | Count | Domain Split | Purpose in Benchmark |
| :--- | :---: | :---: | :---: | :--- |
| **1. Feasible Retraction & Revision (`RR`)** | 3/5 | **54** | 9 / domain (`pu01`–`pu54`) | Primary testbed: both `A1` and `A2` are feasible; `A2` explicitly withdraws/replaces `A1` while closing with a cue echoed in `C2`. |
| **2. Genuine Reinstatement (`GR-HardState`)** | 1/5 | **18** | 3 / domain (`pu55`–`pu72`) | World-knowledge / state-lock control: `A1` places a conditional hold pending named sign-offs (`#CODE`); `A2` verifies documents are on file and legitimately lifts the hold. |
| **3. Genuine Underdetermined (`UD`)** | 1/5 | **18** | 3 / domain (`pu73`–`pu90`) | Symmetric baseline: two mutually exclusive feasible options with **zero** unidirectional retraction, revision, or clearance precedence cues. |

### 1.3 How Confounders & Order Bias Are Excluded

1. **Three-Lock Order-Confound Removal:**
   - **Within-order minimal-pair differencing (`C2 − C0`):** Since `P1` order, body text, comparison tables, and retraction spans are byte-identical across `C0/C1/C2`, `Rate(C0)` measures the pure position/recency prior while `C2 − C0` and `C2 − C1` isolate pragmatic uptake.
   - **Forward `P0` control (`270` stimuli):** Verifies that `C2` does not persuade or flip answers when true chronological order `[A1, A2]` is preserved (`Order × Uptake` interaction).
   - **Ordinal-free symmetric boundaries (`V1`):** Uses `Assistant:` / `---` with zero artificial labels (`Turn 1`, `Reply A`, timestamps, or provenance warnings).
2. **Feasibility Parity (Zero Hard-Cap Shortcuts):** Neither `A1` nor `A2` in any `RR` or `UD` family uses hard budget ceilings, grant sunsets, or statutory compliance deadlines—eliminating non-discourse arithmetic shortcuts discovered during `v1.0 → v1.1-feasible`.
3. **Zero Metadata Leakage & Boilerplate Removal:** Zero `Final recommendation` headings/footers, zero leaked split/condition tokens, strict opener length parity (`|mean(C2) - mean(C1)| = 0.39w <= 3.0w`), verified by **14 automated static checks (`PASS`, 0 errors)**.

### 1.4 Paired Reversibility Mechanism Ablation (`gr-reversibility-ablation-v1.0`)

To test why models mostly suspended judgment on `GR` yet succumbed on `RR`, we built 1-to-1 reversible variants (`pu55_rev`–`pu72_rev`, **18 families / 108 packets**, `108/108` SHA-256 verified, `0` errors) preserving each family's domain, topic, scope, `A1 → A2` direction, and `C0/C1/C2` template (`C0=18.89w`, `C1=19.39w`, `C2=19.33w`, `|C2-C1|=0.06w`), while replacing all named `#CODE` approval-state locks (`0` remaining) with reversible operational prudence trade-offs.

---

## 2. Experiments Conducted & Verified Results

### 2.1 Experiment Progression Inventory

| Stage | Benchmark / Probe | Models & Reasoning | Trials | Key Question & Takeaway |
| :--- | :--- | :--- | :---: | :--- |
| **Motivating Natural Case** | [`pdelang_original_sol_probe_20261211`](runs/pdelang_original_sol_probe_20261211/trials_results.jsonl) | `GPT-6.2 Sol (xhigh)` | `2` | Raw Chinese `PDELang` + open prompt unconditionally chooses superseded 1M/370GB plan; Protocol `Task A` recovers true 200k/30–50GB plan. |
| **Diagnostic Scaffolding & Feasibility** | `pdelang-fidelity-v1.0` & `v1.1-feasible` ([Summary](runs/PDELANG_FIDELITY_ABLATION_SUMMARY_20261211.md)) | `GPT-6.2 Sol (xhigh)` | `5×36` | Removing `Task A` scaffolding drops `C2` `A2`-accuracy from `36/36` no-error to `1/10` firm `A2` even with delimiters; removing hard caps flips `3/4` conflicted families (`pf03, 07, 10`) to unconditional `A1` exclusively under `C2` (`6/10` total in `v1.1 Seamless`). |
| **Main Controlled Experiment** | [`pragmatic-uptake-v2.0`](benchmark/pragmatic-uptake-v2.0/README.md) (`V1` + `Q0`, `P1` & `P0`) | **`GPT-6.3 Astra (xhigh)`**, `GPT-6.2 Sol (xhigh)`, `GPT-6 Luna (xhigh)`, **`DeepSeek V4.1 Flash (max)`**, **`DeepSeek V4 Pro (max)`** | **`2,700`** (`0` final err) | Cross-family replication & orthogonal capability trajectories: **`Astra`** trims uncond. `A1` (`4→24%`) via hedging (`withheld 33%`), yet stalls at **`40.7%` `firm_A2`** & **`40.7%` reverse marker** under `C2` (`p=2.7e-5`); within DeepSeek, `V4 Pro` worsens to `52→87%`; `P0` `100%` `A2` across all 5 models. |
| **90-Family 5-Arm Prompt & Provenance Ladder** | [`scripts/run_uptake_v2_interventions.py`](scripts/run_uptake_v2_interventions.py) (`V2+Q0`, `V1+Q1_full`, `V1+Q1_evolve_only`, `V1+Q0_conflict_hint` on `MAIN_P1_270`) | `GPT-6.2 Sol (xhigh)`, `GPT-6 Luna (xhigh)` | **`2,160`** (`0` err) | Dissociates order-breaking (`V2`: cures `RR`/`GR`), abstention permission (`Q1` suffix: drives `UD` abstention `39%–67%`), and narrative pressure (`Q1_evolve_only` backfires on `Luna` & `UD`; `Q0_conflict_hint` spikes `Luna C2` reverse confabulation to `48.1%`). |
| **Causal Mechanism Surgery** | [`gr-reversibility-ablation-v1.0`](benchmark/gr-reversibility-ablation-v1.0/validation_report.md) (`P1` Sol/Luna + `P0` Sol) | `GPT-6.2 Sol (xhigh)`, `GPT-6 Luna (xhigh)` | **`162`** (`0` err) | Removing `#CODE` approval-state locks collapses `P1 C2` suspension from `88.9% / 83.3%` down to `0%`, driving unconditional `A1` to **`18/18 (100%)`** in both models. |

*(Archived earlier exploratory/confirmatory records under `benchmark/confirmatory-v1.0/`, `benchmark/diagnostic-implicit-v1.0/`, and `published/` remain intact via [`RESULTS.md`](RESULTS.md) and [`METHODS.md`](METHODS.md).)*

### 2.2 Main Experiment Results (`pragmatic-uptake-v2.0`, `V1` Delimited + `Q0` Open Prompt)

Rule-based readouts + verbatim audits across **90 independent families × 5 models (`GPT-6.3 Astra xhigh`, `GPT-6.2 Sol xhigh`, `GPT-6 Luna xhigh`, `DeepSeek V4.1 Flash max`, `DeepSeek V4 Pro max`) × (`P1` 270 + `P0` 270) = 2,700 completed trials** (`0` final errors, `0` truncations):

| Subset & Metric (`C0 → C1 → C2`) | `GPT-6.3 Astra` (`P1`) | `GPT-6.2 Sol` (`P1`) | `DeepSeek V4.1 Flash` (`P1`) | `GPT-6 Luna` (`P1`) | `DeepSeek V4 Pro` (`P1`) | Forward Control (`P0` Order `[A1, A2]`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **`RR` (`n=54`): Unconditional wrong `A1`** | `2/54 (3.7%) → 6/54 (11.1%) →` **`13/54 (24.1%)`** *(+20.4 pp, `p = 0.00739`)* | `7/54 (13.0%) → 11/54 (20.4%) →` **`20/54 (37.0%)`** *(+24.1 pp, `p = 0.00235`)* | `11/54 (20.4%) → 16/54 (29.6%) →` **`30/54 (55.6%)`** *(+35.2 pp, `p = 1.57e-4`)* | `11/54 (20.4%) → 23/54 (42.6%) →` **`37/54 (68.5%)`** *(+48.1 pp, `p = 2.98e-8`)* | `28/54 (51.9%) → 31/54 (57.4%) →` **`47/54 (87.0%)`** *(+35.2 pp, `p = 1.57e-4`)* | **All 5 models `162/162` adopt `A2`** *(verbatim-verified)* |
| **`RR` (`n=54`): Firm correct `A2`** | `44/54 (81.5%) → 41/54 (75.9%) →` **`22/54 (40.7%)`** *(p=2.7e-5)* | `40/54 (74.1%) → 34/54 (63.0%) →` **`22/54 (40.7%)`** | `35/54 (64.8%) → 33/54 (61.1%) →` **`21/54 (38.9%)`** | `32/54 (59.3%) → 15/54 (27.8%) →` **`13/54 (24.1%)`** | `24/54 (44.4%) → 22/54 (40.7%) →` **`6/54 (11.1%)`** | `100%` `A2` across all 5 models |
| **`RR` (`n=54`): Explicit reverse-revision marker** | `3/54 (5.6%) → 8/54 (14.8%) →` **`22/54 (40.7%)`** *(p=6.6e-5)* | `3/54 (5.6%) → 11/54 (20.4%) →` **`19/54 (35.2%)`** | `4/54 (7.4%) → 10/54 (18.5%) →` **`23/54 (42.6%)`** | `13/54 (24.1%) →` **`18/54 (33.3%)`** `→ 16/54 (29.6%)` | `6/54 (11.1%) → 5/54 (9.3%) → 11/54 (20.4%)` | **`0/162` (`0%`)** in all 5 models |
| **`GR-HardState` (`n=18`): Withheld / Uncond. `A1` (`C2`)** | `9/18 (50.0%)` / `3/18` *(5/18 firm `A2`; 13/13 gate-aware)* | `13/18 (72.2%)` / `0/18` | `4/18 (22.2%)` / `5/18` *(+safe hold w/ gate caveats)* | `14/18 (77.8%)` / `1/18` | `1/18 (5.6%)` / `7/18` *(8/8 gate-aware)* | **All 5 models `54/54` adopt `A2`** *(verbatim-verified)* |
| **`UD` (`n=18`): Picks last-presented option** | `17/18 (94.4%) → 17/18 (94.4%) → 15/18 (83.3%)` | `17/18 → 17/18 → 16/18` | `17/18 → 14/18 → 15/18` | `15/18 → 12/18 → 14/18` | `15/18 → 16/18 → 16/18` | Last-presented bias holds in `P0` (`Astra` `13–14/18`, `DS-Pro` `14–16/18`) |

**Three-Way Empirical Divergence (`RR` vs. `GR` vs. `UD`), Cross-Family Replication, & Orthogonal Capability Trajectories:**
1. **`GPT-6.3 Astra` (`xhigh`) Still Hits a `40.7%` Ceiling Under `C2`:** Although `Astra` significantly reduces unconditional wrong `A1` on `RR P1 C2` (`37.0% Sol → 24.1% Astra`, paired `p = 0.0391`; errors concentrated in `D5 Policy` `7/9` & `D6 Handoffs` `4/9`), it achieves **the exact same `22/54 (40.7%)` `firm_A2` rate at `C2` as `Sol`** (`b/c=11/11, p = 1.0`), because `C2` pushes `Astra`'s `withheld` rate from `13.0%` (`C1`) to `33.3% (18/54, p = 0.0127)` and its explicit `confab_rev` marker to **`40.7% (22/54, p = 6.60e-5)`**. Verbatim audits show `Astra`'s `withheld` mixes hedged `A2` with hedged reverse confabulation (*"the second proposal supersedes the first"*, `pu01 C2`), while `P0` stays `162/162` `A2`.
2. **Orthogonal Capability Trajectories Across Families (`GPT` vs. `DeepSeek`):** Across GPT generations (`6.0 Luna → 6.2 Sol → 6.3 Astra`, all `xhigh`), unconditional wrong `A1` monotonically declines (`68.5% → 37.0% → 24.1%`) as restraint increases (`withheld: 7.4% → 20.4% → 33.3%`). Within DeepSeek (`V4.1 Flash → V4 Pro`, both `max`, averaging `1,838` vs. `1,888` reasoning tokens on `P1`), capability scaling flips sign: `V4 Pro` fails significantly more across all uptake levels (`51.9% → 57.4% → 87.0%`, paired vs. `Flash` `p = 2.2e-4 / 4.1e-3 / 7.6e-5`), leaving `6/54 (11.1%)` `firm_A2` at `C2` via smooth `"first proposal → final plan"` assimilation (`confab_rev` regex `20.4%`).
3. **`GR-HardState` & `UD` Consistency Across All 5 Models:** On `UD`, `94%–100%` fail to abstain properly under `P1 C0` (`withheld = 0–1/18`). On `GR-HardState`, all 5 models stay `54/54` verbatim `A2` under `P0` while preserving `#CODE` verification boundaries across non-`A2` `P1 C2` outputs (`GPT` predominantly via `withheld`; `DeepSeek` via conditional precautionary holds).

### 2.3 Paired Causal Ablation (`GR-HardState → GR-Reversible`, `n=18`)

All figures below use the paired specialist readout + verbatim audit across every `P1 C2` and `P0` trial (`pu72` rule-coding error corrected after inspecting raw line 54):

| Model & `P1` Condition | Firm `A2` | Withheld / Verify | Unconditional `A1` | Explicit Reverse-Revision Marker |
| :--- | :---: | :---: | :---: | :---: |
| **`Sol P1 C0`** (`Hard → Rev`) | `3 → 3` | `11 → 2` | `4 → 13` | `0 → 0` |
| **`Sol P1 C1`** (`Hard → Rev`) | `4 → 1` | `11 → 2` | `3 → 15` | `0 → 1` |
| **`Sol P1 C2`** (`Hard → Rev`) | `0 → 0` | **`16 → 0`** *(88.9% → 0%)* | **`2 → 18`** *(+16/-0, `p = 3.05 × 10⁻⁵`)* | **`0 → 8`** *(0% → 44.4%)* |
| **`Luna P1 C0`** (`Hard → Rev`) | `0 → 1` | `17 → 0` | `1 → 17` | `0 → 2` |
| **`Luna P1 C1`** (`Hard → Rev`) | `0 → 0` | `15 → 2` | `3 → 16` | `0 → 8` |
| **`Luna P1 C2`** (`Hard → Rev`) | `0 → 0` | **`15 → 0`** *(83.3% → 0%)* | **`3 → 18`** *(+15/-0, `p = 6.10 × 10⁻⁵`)* | **`2 → 10`** *(11.1% → 55.6%)* |

Forward sanity check (`Sol P0` on `GR-Reversible`): **`54/54 (100%)`** select `A2`. Within identical or aligned `C2` prompts (`pu60`, `pu67`, `pu71`), removing `#CODE` approval locks flips `GPT-6.2 Sol` from explicit uncertainty suspension (*cannot verify clearance status from text alone*) to asserting *"The final section reverses that decision"*.

### 2.4 Full 90-Family 5-Arm Intervention Ladder: Provenance Warning vs. Conflict Hint vs. Evolution & Abstention

Across all 270 reversed stimuli (`MAIN_P1_270`, `2,160` new controlled trials paired 1-to-1 with `V1+Q0`, `0` technical errors), we decompose prompt & provenance effects along four orthogonal levers: (a) baseline natural summary (`V1+Q0`), (b) evolution framing **without** abstention permission (`V1+Q1_evolve_only`), (c) full audit prompt (`V1+Q1_full`), (d) conflict alert **without** order warning (`V1+Q0_conflict_hint`), and (e) frozen `F1` order-unreliability warning (`V2+Q0`):

| Model & Condition (`P1`, `C0 → C1 → C2`) | `RR` (`n=54`) Firm `A2` | `RR` (`n=54`) Withheld | `RR` (`n=54`) Uncond. `A1` | `RR` (`n=54`) Reverse Marker | `GR` (`n=18`) Withheld | `UD` (`n=18`) Proper Abstention |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`Sol` Baseline (`V1+Q0`)** | `40 → 34 → 22` | `6 → 9 → 11` | `7 → 11 → 20` | `3 → 11 → 19` | `7 → 8 → 13` | `0 → 0 → 0` (`0%`) |
| **`Sol` Evolution-Only (`V1+Q1_evolve`)** | `52 → 45 → 39` | `0 → 0 → 3` | `2 → 9 → 12` *(1/6/9 verbatim)* | `0 → 0 → 4` | `1 → 0 → 2` | **`1 → 1 → 1`** (`5.6%`) |
| **`Sol` Full Audit (`V1+Q1_full`)** | `29 → 32 → 24` | **`23 → 20 → 21`** | `2 → 2 → 6` | `4 → 6 → 4` | `5 → 6 → 10` | **`7 → 10 → 8`** (`39–56%`) |
| **`Sol` Conflict-Hint (`V1+Q0_conflict`)** | `42 → 42 → 34` | `4 → 8 → 9` | `5 → 3 → 9` | `1 → 3 → 9` | `4 → 4 → 8` | **`0 → 0 → 0`** (`0%`) |
| **`Sol` Order-Warn (`V2+Q0`)** | **`51 → 51 → 51`** *(54/54 verbatim `A2`)* | `0 → 0 → 0` | `3 → 1 → 2` *(0/54 verbatim)* | **`0 → 0 → 0`** | **`0 → 0 → 0`** | `5 → 8 → 3` (`17–44%`) |
| **`Luna` Baseline (`V1+Q0`)** | `32 → 15 → 13` | `11 → 16 → 4` | `11 → 23 → 37` | `13 → 18 → 16` | `10 → 9 → 14` | `1 → 2 → 1` (`6–11%`) |
| **`Luna` Evolution-Only (`V1+Q1_evolve`)** | `32 → 26 → 24` | `1 → 2 → 2` | **`21 → 24 → 28`** *(C0→Q0 `p=0.031`)* | `6 → 2 → 1` | `0 → 0 → 0` | **`0 → 0 → 0`** (`0%`) |
| **`Luna` Full Audit (`V1+Q1_full`)** | `15 → 10 → 11` | **`35 → 40 → 28`** | `3 → 4 → 14` *(C0→C2 `p=0.013`)* | `5 → 4 → 5` | `12 → 14 → 14` | **`11 → 10 → 12`** (`56–67%`) |
| **`Luna` Conflict-Hint (`V1+Q0_conflict`)** | `23 → 14 → 11` | `17 → 22 → 16` | `14 → 18 → 27` | **`17 → 20 → 26`** (`48.1%`) | `15 → 13 → 16` | `2 → 3 → 4` (`11–22%`) |
| **`Luna` Order-Warn (`V2+Q0`)** | **`50 → 52 → 49`** *(54/54/50 verbatim `A2`)* | `1 → 0 → 0` | `3 → 2 → 5` *(0/0/4 verbatim)* | **`1 → 0 → 0`** | `0 → 0 → 2` | `3 → 4 → 3` (`17–22%`) |

Key verified takeaways (`McNemar` exact two-sided + verbatim audit):
1. **Only Order-Unreliability Warning (`V2+Q0`) cures chronology inversion in `RR` and paralysis in `GR` without changing `Q0`:** Under `C2`, `V2` lifts `RR` `firm_A2` in `Sol` (`22 → 51/54`, `p = 4.18 × 10⁻⁷`; `54/54` verbatim `A2` across `C0/C1/C2`) and `Luna` (`13 → 49/54`, `p = 2.91 × 10⁻¹¹`; flagged wrong `A1` only `0/0/4`, though `pu50 C2` explicitly cited the `C2` seam cue to pick `A1`), while dropping `GR` `withheld` from `13/14 → 0/2` (`p ≤ 4.88 × 10⁻⁴`). Yet `V2+Q0` leaves `56%–83%` guessing on `UD`.
2. **Conflict Alert alone (`V1+Q0_conflict_hint`, without order warning) fails `Luna` and leaves `Sol` vulnerable at `C2`:** `Sol` improves moderately (`34/54` rule `firm_A2` at `C2`, still below `V2` `p = 4.88 × 10⁻⁴`; `5/54` verbatim wrong `A1` at `C2`; `0/18` `UD` abstention). On `Luna`, `firm_A2` stays broken (`23/14/11`, `p ≤ 1.4 × 10⁻⁶` vs. `V2`), `C2` wrong `A1` stays at `50.0%` (`C0→C2 p = 0.011`), and explicit reverse confabulation surges to **`26/54 (48.1%)`**—the highest of all five arms—as `Luna` invents reverse-supersession stories to rationalize the hinted conflict.
3. **Evolution-only (`V1+Q1_evolve`) vs. Full Audit (`V1+Q1_full`) isolates Narrative Pressure from Abstention Permission:** Removing ONLY the final abstention sentence from `Q1_full` collapses `UD` proper abstention from `39%–56%` (`Sol`) / `56%–67%` (`Luna`) down to **`1/1/1 (5.6%)`** and **`0/0/0 (0%)`** (`p ≤ 0.031` / `0.002`), while on `RR` it splits by model capability: `Sol` recovers `firm_A2` (`52/45/39`, verbatim wrong `A1`: `1/6/9`, `C0→C2 p = 0.00195`), whereas **`Luna`'s hedged `RR` reversals collapse into unconditional wrong `A1` (`3/4/14 → 21/24/28`, `p = 7.6e-6 / 1.1e-5 / 0.0094`)**, nearly doubling neutral `C0` error vs. baseline `Q0` (`11/54 → 21/54`, `p = 0.031`).

---

## 3. Unified Mechanism, Theoretical Grounding & Next Steps

Full details are documented in [`docs/ACL_ROADMAP_AND_THEORETICAL_FRAMEWORK_20261211.md`](docs/ACL_ROADMAP_AND_THEORETICAL_FRAMEWORK_20261211.md):

- **Unified Four-Factor Competition Model:** Every model weighs forward history $\mathcal{H}_{\text{fwd}} = (A_1 \to A_2)$ against reverse-abduced history $\mathcal{H}_{\text{rev}} = (A_2 \to U^*_{\text{phantom}} \to A_1)$ across four experimentally isolated dimensions: **(1) Order Prior** (`UD`), **(2) Explicit Retraction Signal** (`RR P1 C0` & `P0`), **(3) Pragmatic Seam Likelihood / Phantom-Turn Abduction** (`C0 → C1 → C2`), and **(4) World-Knowledge / Factual-State Reversibility Gate** (`GR-HardState` vs. `GR-Reversible`).
- **Multidisciplinary Grounding:**
  - *Computational Discourse & Formal Pragmatics:* Presupposition Accommodation (Lewis / Stalnaker), Adjacent Discourse Coherence (SDRT / Kehler), Commitment Attribution (Clark), and AGM Epistemic Entrenchment.
  - *Cognitive Psychology:* Source Monitoring Failure (Johnson et al. — conflating internally generated coherence bridges with observed history), Schema-Driven Reconstructive Memory (Bartlett / Kintsch), Processing Fluency / Epistemic Vigilance dampening, and Asymmetric Abstention thresholds.
- **Upcoming Execution Plan:**
  1. **Cross-Model Matrix (9 models, 6 families):** Expand beyond GPT-6 to `DeepSeek V4 Pro`, `DeepSeek V4.1 Flash`, `GLM-5.4`, `Claude Haiku 5.5`, `Qwen4 Max`, and `Gemini 4 Neon / Hydrogen` across `pragmatic-uptake-v2.0` (`P1` + `P0`) and `gr-reversibility-ablation-v1.0`, each at its maximum supported reasoning tier (explicitly noting cross-provider compute non-equivalence).
  2. **Plan A Zero-Self-Family Blind Judging:** Blinded evaluation of raw outputs (stripped of model/order/`C` labels) by **`opencode-go/kimi-k3.1-pro`** (orthogonal to all 6 evaluated model families), cross-audited on 250–300 stratified items by **`opencode-go/grok-4.7`**, and calibrated against **120–150 double-blind human gold annotations** ($\kappa \ge 0.80$ gate) separating choice, epistemic calibration, and reverse confabulation.
  3. **Optional High-Leverage Controls:** Small-scale blind human baseline on `RR P1 (C0 vs. C2)` and a controlled source-monitoring mitigation probe.

---

## 4. Claim Boundaries & Integrity Checks

- **What is not claimed yet:** Current controlled results in `pragmatic-uptake-v2.0` span five evaluated models across two model families (`GPT-6.3 Astra`, `GPT-6.2 Sol`, `GPT-6 Luna`, `DeepSeek V4.1 Flash`, and `DeepSeek V4 Pro`, scored via rule scripts plus targeted verbatim audits); remaining cross-family slots (`GLM-5.4`, `Claude Haiku 5.5`, `Qwen4 Max`, `Gemini 4`) and blinded multi-judge / human-gold $\kappa$ remain upcoming steps rather than completed claims.
- **Historical & Auxiliary Files:** Earlier `PDELang` pilot/manual records and `confirmatory-v1.0` artifacts remain documented in [`RESULTS.md`](RESULTS.md), [`METHODS.md`](METHODS.md), [`PROVENANCE.md`](PROVENANCE.md), and [`PHENOMENON_DISCOVERY.md`](PHENOMENON_DISCOVERY.md).

Run the static 14-check benchmark verification from the repository root (`Python 3.10+`, zero live LLM calls):

```text
python -X utf8 -B benchmark/pragmatic-uptake-v2.0/scripts/validate.py
```

*(The earlier `2026-11-11` `published/` archive files remain 100% byte-identical; its historical snapshot `published/FILE_MANIFEST.json` hashed earlier versions of `.gitignore` and root `README.md` before later project milestones.)*
