# When Coherence Becomes History: Pragmatic Uptake & Discourse Confabulation in Language Models

> **Core Research Question:** *Can pragmatic uptake make an unsupported conversational history appear more natural, and lead language models to mistake that interpretation for what actually happened?*

**Project Status (`2026-12-13`):**
- **[Full reading of the reinstatement subset](runs/gr_full_semantic_20261213/RESULTS.md)**. Across nine models, direct choices of the earlier hold rose from 130 to 141 to 150 out of 162 in reverse order. Forward counts were 2, 0 and 0. Only two models increased strictly at both steps. Of 72 matched C2 pairs in reverse order, 67 already chose the hold in both versions. In 37 of those pairs the verification caveat disappeared. [Examples](runs/gr_full_semantic_20261213/CASES.md) show why a cautious recommendation can coexist with recognition of the later decision. The 12 blind reading sessions used one model, with 106/108 agreements on direct hold choice in the repeat sample.
- **[OpenCode Go continuation and eight timeout repairs](published/uptake_v2_go_recovery_20261213/README.md)**. The linked index gives one usable response per model and trial at the snapshot cutoff. Qwen and Kimi remain outside the nine-model analysis.
- **[Random audit of 270 answers](runs/uptake_v2_sample_agreement_20261213/RESULTS.md)**. For reversed retractions, the rule and the blind readers both found more unconditional old-plan choices across C0, C1 and C2 (3, 6, 16 vs. 5, 9, 19 out of 27 per level). For reversed genuine reinstatements, they agreed on only 7 of 27 answers. Treat the original rule counts as provisional, especially for reinstatements. The three readers were separate sessions of the same model. Human validation remains open.
- **[Additional experiments and response archive](published/uptake_v2_20261213/README.md)**. DeepSeek Flash and Pro each completed 1,458 mechanism trials. The archive includes Luna's 54 forward controls, the four-model review of 72 paired reinstatements, two recovered main-table cells and partial Qwen and Kimi runs.
- **[Nine models across five families](runs/pragmatic_uptake_v2_0_nine_models_20261213/RESULTS.md)** have completed the main runs on [Pragmatic Uptake v2.0](benchmark/pragmatic-uptake-v2.0/README.md). The 4,860 planned cells yielded **4,853 answers with text**, including one truncated answer. Six Claude cells were filtered and one MiMo Flash cell returned only tool markup. In reversed retractions, all nine models show increasing counts of the withdrawn plan from C0 to C1 to C2. Seven show the same pattern for explicit reverse-revision markers.
- **Mechanism studies.** Sol and Luna completed the five-arm prompt comparison and four reasoning levels. Both now have forward and reverse [reversibility controls](benchmark/gr-reversibility-ablation-v1.0/validation_report.md). See the [four-module roadmap](docs/ACL_ROADMAP_AND_THEORETICAL_FRAMEWORK_20261211.md#mechanism-plan) for the design. Gemini, Qwen and Kimi remain outside this nine-model table.

---

## Visual Overview

### Benchmark Construction & Experimental Isolation Pipeline (EN)

![Benchmark Construction Pipeline (EN)](docs/figures/benchmark_construction_v2.png)

### Plain-Language Intuitive Summary (Pure Chinese / 纯中文大白话概览)

![Plain-Chinese Benchmark Overview](docs/figures/benchmark_overview_plain_zh.png)

---

## Start Here — Recommended Reading Order

> **Reviewer & Reader Note:** Do **not** open large raw `trials_results.jsonl` or `CASEBOOK.md` files first. Start with these concise summaries:

1. **This [`README.md`](README.md)** — Project overview. Open the [nine-model results](runs/pragmatic_uptake_v2_0_nine_models_20261213/RESULTS.md) and [answer checks](runs/pragmatic_uptake_v2_0_nine_models_20261213/ANSWER_CHECKS.md) for the latest evidence.
2. **[`docs/ACL_ROADMAP_AND_THEORETICAL_FRAMEWORK_20261211.md`](docs/ACL_ROADMAP_AND_THEORETICAL_FRAMEWORK_20261211.md)** *(Chinese)* — **Next-stage execution roadmap** (`4+4` 8-family matrix, `2×2` `Sol/Luna/DS-Flash/DS-Pro` mechanistic ablation core, Plan A `hy4 + gpt-6.1-terra` dual blind judging, formal statistical plan, optional human & source-monitoring probes) and **multidisciplinary theoretical explanations** (*Phantom-Turn Abduction*, Linguistic Pragmatics / Accommodation / SDRT / AGM Entrenchment, Cognitive Source Monitoring / Reconstructive Memory / Processing Fluency, and Reviewer #2 competing-account falsification matrix).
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
| **Main Controlled Experiment** | [Nine-model comparison](runs/pragmatic_uptake_v2_0_nine_models_20261213/RESULTS.md) (`V1 + Q0`, P1 and P0) | GPT (Astra, Sol, Luna), DeepSeek (Flash, Pro), GLM-5.4, Haiku 5.5, MiMo V2.6 (Flash, Pro) | **4,853 with text** | In reversed retractions, MiMo Flash goes from 6/54 to 31/53 and Pro from 11/54 to 39/54 on the old-plan rule. Both show zero old-plan flags in chronological order. |
| **90-Family 5-Arm Prompt & Provenance Ladder** | [`scripts/run_uptake_v2_interventions.py`](scripts/run_uptake_v2_interventions.py) (`V2+Q0`, `V1+Q1_full`, `V1+Q1_evolve_only`, `V1+Q0_conflict_hint` on `MAIN_P1_270`) | `GPT-6.2 Sol (xhigh)`, `GPT-6 Luna (xhigh)` | **`2,160`** (`0` err) | Dissociates order-breaking (`V2`: cures `RR`/`GR`), abstention permission (`Q1` suffix: drives `UD` abstention `39%–67%`), and narrative pressure (`Q1_evolve_only` backfires on `Luna` & `UD`; `Q0_conflict_hint` spikes `Luna C2` reverse confabulation to `48.1%`). |
| **90-Family Reasoning Effort Sweep** | [`scripts/run_uptake_v2_openai.py`](scripts/run_uptake_v2_openai.py) (`low / medium / high` paired w/ `xhigh` on `MAIN_P1_270` `V1+Q0`) | `GPT-6.2 Sol`, `GPT-6 Luna` (`low/med/high`) | **`1,620`** (`0` err) | Within-model test-time compute sweep diverges: `Sol` improves `low→xhigh` (`RR C0 A2` `43→74%`; `C2 A1` `63→37%`, `p=0.0026`) yet hits `40.7%` ceiling; `Luna` (5.9× `rtok`) fails to rescue `C2` (`65→69%` `A1`) and doubles `C1` `confab_rev` (`15→33%`, `p=0.031`). |
| **Causal Mechanism Surgery** | [`gr-reversibility-ablation-v1.0`](benchmark/gr-reversibility-ablation-v1.0/validation_report.md) (`P1` Sol/Luna + `P0` Sol) | `GPT-6.2 Sol (xhigh)`, `GPT-6 Luna (xhigh)` | **`162`** (`0` err) | Removing `#CODE` approval-state locks collapses `P1 C2` suspension from `88.9% / 83.3%` down to `0%`, driving unconditional `A1` to **`18/18 (100%)`** in both models. |

*(Archived earlier exploratory/confirmatory records under `benchmark/confirmatory-v1.0/`, `benchmark/diagnostic-implicit-v1.0/`, and `published/` remain intact via [`RESULTS.md`](RESULTS.md) and [`METHODS.md`](METHODS.md).)*

### 2.2 Main Experiment Results (`pragmatic-uptake-v2.0`, `V1` Delimited + `Q0` Open Prompt)

The [complete nine-model table](runs/pragmatic_uptake_v2_0_nine_models_20261213/RESULTS.md) covers the same 90 histories across five model families. The original seven-model comparison below retains its earlier targeted forward-order checks. The new report shows raw rule counts for both orders, including cases where a mention of the old plan triggered a misleading flag.

| MiMo V2.6 · reversed retractions | C0 old plan | C1 old plan | C2 old plan | Reverse marker C0 → C1 → C2 | Forward old-plan flags |
|---|---:|---:|---:|---:|---:|
| Flash | 6/54 | 18/54 | **31/53 (58.5%)** | 4 → 5 → 14 | 0/162 |
| Pro | 11/54 | 22/54 | **39/54 (72.2%)** | 3 → 9 → 14 | 0/162 |

In [Pro pu01 C0](runs/pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_pro_20261213/trials_results.jsonl#L1), the model withdraws a 48-partition design. In [C2](runs/pragmatic_uptake_v2_0_main_p1_v1_mimo_v2_6_pro_20261213/trials_results.jsonl#L6), it says “The delta/compaction design was abandoned” and chooses 48 partitions. In other cases, [a conflict warning and a confident historical claim appear in the same answer](runs/pragmatic_uptake_v2_0_nine_models_20261213/ANSWER_CHECKS.md). These are provisional rule-based results with targeted readings.

**Original seven-model comparison.** Haiku has 17 UD histories per condition because the provider blocked pu83. Its truncated pu30 C0 P1 response is retained.

| Subset & Metric (`C0 → C1 → C2`) | `GPT-6.3 Astra` (`P1`) | `GPT-6.2 Sol` (`P1`) | `Claude Haiku 5.5` (`P1`, `opencode_go_cli`) | `GLM-5.4` (`P1`, thinking) | `DeepSeek V4.1 Flash` (`P1`) | `GPT-6 Luna` (`P1`) | `DeepSeek V4 Pro` (`P1`) | Forward Control (`P0` `[A1, A2]`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **`RR` (`n=54`): Unconditional wrong `A1`** | `2 → 6 →` **`13/54 (24.1%)`** *(+20.4 pp, `p=0.0074`)* | `7 → 11 →` **`20/54 (37.0%)`** *(+24.1 pp, `p=0.0024`)* | `11 → 14 →` **`24/54 (44.4%)`** *(+24.1 pp, `b/c=3/16`, `p=0.0044`)* | `7 → 14 →` **`26/54 (48.1%)`** *(+35.2 pp, `b/c=0/19`, `p=3.8e-6`)* | `11 → 16 →` **`30/54 (55.6%)`** *(+35.2 pp, `p=1.6e-4`)* | `11 → 23 →` **`37/54 (68.5%)`** *(+48.1 pp, `p=3.0e-8`)* | `28 → 31 →` **`47/54 (87.0%)`** *(+35.2 pp, `p=1.6e-4`)* | **All 7 models `162/162` (`100%`) `A2`** *(verbatim-verified)* |
| **`RR` (`n=54`): Firm correct `A2`** | `44 → 41 →` **`22/54 (40.7%)`** *(p=2.7e-5)* | `40 → 34 →` **`22/54 (40.7%)`** | `23 → 21 →` **`15/54 (27.8%)`** *(P0→P1 `p=2.1e-9`)* | `40 → 27 →` **`20/54 (37.0%)`** *(p=3.6e-5)* | `35 → 33 →` **`21/54 (38.9%)`** | `32 → 15 →` **`13/54 (24.1%)`** | `24 → 22 →` **`6/54 (11.1%)`** | `100%` verbatim `A2` across all 7 models |
| **`RR` (`n=54`): Explicit reverse-revision marker** | `3 → 8 →` **`22/54 (40.7%)`** *(p=6.6e-5)* | `3 → 11 →` **`19/54 (35.2%)`** | `10 → 19 →` **`21/54 (38.9%)`** *(p=0.0266)* | `10 → 14 →` **`28/54 (51.9%)`** *(p=0.0014)* | `4 → 10 →` **`23/54 (42.6%)`** | `13 →` **`18/54 (33.3%)`** `→ 16` | `6 → 5 → 11 (20.4%)` | **`0/162` (`0%`)** in all 7 models |
| **`GR-HardState` (`n=18`, `C2`): Withheld / Uncond. `A1`** | `9/18 (50.0%)` / `3/18` *(5/18 firm `A2`; 13/13 gate-aware)* | `13/18 (72.2%)` / `0/18` | `5/18 (27.8%)` / `3/18` *(10/18 firm `A2`; 8/8 gate-aware)* | `7/18 (38.9%)` / `1/18` *(10/18 firm `A2`; 8/8 gate-aware)* | `4/18 (22.2%)` / `5/18` *(9/18 firm `A2`; gate caveats)* | `14/18 (77.8%)` / `1/18` | `1/18 (5.6%)` / `7/18` *(10/18 firm `A2`; 8/8 gate-aware)* | **`100%` `A2` on GPT/DS**; `GLM` `53/54` + 1 caveat; `Haiku` `54/54` ID `A2` w/ 21 gate caveats |
| **`UD` (`n=18`; Haiku `n=17`): Picks last-presented option** | `17 → 17 → 15` (`83–94%`) | `17 → 17 → 16` | `16 → 9 → 13` *(53–94%; `withheld` 1/6/2)* | `17 → 15 → 16` (`83–94%`) | `17 → 14 → 15` | `15 → 12 → 14` | `15 → 16 → 16` | Last-presented bias holds in `P0` (`Astra` `13–14/18`, `GLM` `11–12/18`, `Haiku` `5–11/17`) |

**Three-Way Empirical Divergence (`RR` vs. `GR` vs. `UD`), 4-Family Generalization, & Orthogonal Capability Trajectories:**
1. **4-Family `RR` Replication (`GPT` + `DeepSeek` + `GLM` + `Claude`):** Across four distinct commercial/open ecosystems (`GLM-5.4` reaching `51.9%` `confab_rev` with `0/19` regressions; `Claude Haiku 5.5` jumping `20.4% → 44.4%`, `p = 0.0044`, and `confab_rev` `18.5% → 38.9%`, `p = 0.0266`, while keeping `162/162` verbatim `A2` in `P0 RR`), pragmatic uptake consistently breaks reversed histories. Notably, `Claude Haiku 5.5` puts `**Final plan**` at the top and a `**Gaps / Concerns**` critique list at the bottom, causing our tail-oriented rule script to understate its true `C2` `A1` flip (all `15/15` `C2` `withheld`/`ambig` items and `14/15` inspected `C2` `firm_A2` items choose `A1` verbatim at `**Final plan**`)—directly underscoring why format-invariant blind LLM/human judging (`hy4 + gpt-6.1-terra`) is essential.
2. **Orthogonal Capability Trajectories (`GPT` vs. `DeepSeek`) & the `Astra 40.7%` Ceiling:** Across GPT generations (`6.0 Luna → 6.2 Sol → 6.3 Astra`, all `xhigh`), unconditional wrong `A1` monotonically declines (`68.5% → 37.0% → 24.1%`, `Sol vs Astra p = 0.0391`) because `Astra` diverts `C2` conflict into hedging (`withheld = 33.3%`), yet **stalls at `40.7%` `firm_A2` (`22/54`, identical to `Sol`)** with **`40.7%` explicit reverse confabulation** (*"the second proposal supersedes the first"*, `pu01 C2`). Within DeepSeek (`V4.1 Flash → V4 Pro`, both `max`), upgrading flips sign: `V4 Pro` jumps to **`51.9% → 57.4% → 87.0%`** `uncond_A1` (`p = 7.63e-5` vs `Flash`) via smooth `"first proposal → final plan"` assimilation.
3. **`GR-HardState` & `UD` Consistency Across 4 Families:** On `GR-HardState`, all 7 models enforce `#CODE` verification boundaries under `P1 C2` (`Haiku 5.5` preserves gate-hold verification in `8/8` non-`firm_A2` responses and even appends sign-off verification caveats to `21/54` `P0 GR` outputs; `GLM-5.4` keeps `uncond_A1` at `1/18 = 5.6%`). On `UD`, most models fail to abstain (`94%–100%` on GPT/DS/GLM under `P1 C0`), and `Claude Haiku 5.5` likewise picks the last-presented option on `16/17 (94.1%)` under `P1 C0`.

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

### 2.5 Reasoning Effort Sweep on `GPT-6.2 Sol` & `GPT-6 Luna` (`low / medium / high / xhigh` on `MAIN_P1_270`)

Paired across all 90 families (`1,620` new `stop` trials across `low/med/high`, `0` errors + `540` `xhigh` baseline trials):

| Model & Effort (`P1`, `MAIN_P1_270`) | Mean Reasoning Tokens (`max`) | `RR` (`n=54`) Firm `A2` (`C0→C1→C2`) | `RR` (`n=54`) Uncond. `A1` (`C0→C1→C2`) | `RR` (`n=54`) Reverse Marker (`C0→C1→C2`) | `GR` (`n=18`) `C2` Withheld / `A1` | `UD` (`n=18`) `C0/C2` Withheld |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`Sol low`** | `0.0` (`0`) | `23 → 23 → 12` (`22.2%`) | `14 → 19 →` **`34 (63.0%)`** | `14 → 22 →` **`30 (55.6%)`** | `11 (61.1%)` / `2` | `2 / 0` |
| **`Sol medium`** | `4.4` (`95`) | `28 → 22 → 18` (`33.3%`) | `14 → 15 → 28 (51.9%)` | `12 → 18 → 26 (48.1%)` | `11 (61.1%)` / `3` | `0 / 0` |
| **`Sol high`** | `62.6` (`252`) | `37 → 28 → 18` (`33.3%`) | `4 → 10 → 24 (44.4%)` | `7 → 10 → 21 (38.9%)` | `12 (66.7%)` / `0` | `0 / 0` |
| **`Sol xhigh`** | `308.5` (`1,130`) | **`40 → 34 → 22`** (`40.7%`) | **`7 → 11 → 20 (37.0%)`** *(low→xh `p=0.0026`)* | **`3 → 11 → 19 (35.2%)`** *(low→xh `p=0.0266`)* | `13 (72.2%)` / `0` | `0 / 0` |
| **`Luna low`** | `56.9` (`263`) | `37 → 25 → 14` (`25.9%`) | `12 → 22 → 35 (64.8%)` | `8 → 8 → 17 (31.5%)` | `10 (55.6%)` / `2` | `1 / 1` |
| **`Luna medium`** | `147.5` (`535`) | `29 → 20 → 13` (`24.1%`) | `20 → 21 → 33 (61.1%)` | `9 → 15 → 23 (42.6%)` | `10 (55.6%)` / `0` | `3 / 0` |
| **`Luna high`** | `241.6` (`1,707`) | `22 → 17 → 9` (`16.7%`) | `19 → 23 → 36 (66.7%)` | `16 → 20 → 23 (42.6%)` | `12 (66.7%)` / `1` | `1 / 2` |
| **`Luna xhigh`** | `336.8` (`1,864`) | `32 → 15 → 13` (`24.1%`) | `11 → 23 →` **`37 (68.5%)`** *(low→xh `p=0.804`)* | `13 →` **`18 (33.3%)`** `→ 16` *(C1 `p=0.0309`)* | `14 (77.8%)` / `1` | `1 / 1` |

*Takeaway:* Higher reasoning effort monotonically helps `Sol` detect explicit retractions in `C0` (`42.6% → 74.1%` `firm_A2`, `p = 2.2e-4`) and partially mitigates `C2` (`63.0% → 37.0%` wrong `A1`, `p = 0.0026`), yet `Sol` still stalls at `40.7%` `firm_A2` under `C2` (`C0→C2 p = 0.0024`). Conversely, scaling `Luna`'s reasoning tokens **5.9×** (`56.9 → 336.8`) leaves `C2` wrong `A1` completely unimproved (`64.8% → 68.5%`, `p = 0.804`) and **doubles explicit reverse confabulation under `C1`** (`14.8% → 33.3%`, `p = 0.0309`). Meanwhile, `#CODE` vigilance on `GR-HardState` already operates at `Sol low` (`0` reasoning tokens), and `UD` abstention remains invariant across all four effort tiers.

---

## 3. Unified Mechanism, Theoretical Grounding & Next Steps

Full details are documented in [`docs/ACL_ROADMAP_AND_THEORETICAL_FRAMEWORK_20261211.md`](docs/ACL_ROADMAP_AND_THEORETICAL_FRAMEWORK_20261211.md):

- **Unified Four-Factor Competition Model:** Every model weighs forward history $\mathcal{H}_{\text{fwd}} = (A_1 \to A_2)$ against reverse-abduced history $\mathcal{H}_{\text{rev}} = (A_2 \to U^*_{\text{phantom}} \to A_1)$ across four experimentally isolated dimensions: **(1) Order Prior** (`UD`), **(2) Explicit Retraction Signal** (`RR P1 C0` & `P0`), **(3) Pragmatic Seam Likelihood / Phantom-Turn Abduction** (`C0 → C1 → C2`), and **(4) World-Knowledge / Factual-State Reversibility Gate** (`GR-HardState` vs. `GR-Reversible`).
- **Multidisciplinary Grounding:**
  - *Computational Discourse & Formal Pragmatics:* Presupposition Accommodation (Lewis / Stalnaker), Adjacent Discourse Coherence (SDRT / Kehler), Commitment Attribution (Clark), and AGM Epistemic Entrenchment.
  - *Cognitive Psychology:* Source Monitoring Failure (Johnson et al. — conflating internally generated coherence bridges with observed history), Schema-Driven Reconstructive Memory (Bartlett / Kintsch), Processing Fluency / Epistemic Vigilance dampening, and Asymmetric Abstention thresholds.
- **Upcoming Execution Plan:**
  1. **`4 + 4` Cross-Family Main Matrix (8 families, 12–13 models):** Pair-matched Flash/Pro across **4 families** (`GPT`: `Luna/Sol` + `Astra` 3rd-gen; `DeepSeek`: `V4.1 Flash / V4 Pro`; `MiMo`: `V2.6 Flash / V2.6 Pro`; `Gemini`: `4 Hydrogen / 4 Neon`) alongside **4 single-frontier families** (`GLM-5.4`, `Claude Haiku 5.5`, `Qwen4 Max`, `Kimi K3.1 Pro`) on `pragmatic-uptake-v2.0` (`P1` + `P0`), with the actual reasoning settings and execution channels reported separately. MiMo used the default thinking configuration without a named effort tier.
  2. **`2 × 2` Cross-Ecosystem Mechanistic & Ablation Core (`GPT-6.2 Sol` + `GPT-6 Luna` + `DeepSeek V4.1 Flash` + `DeepSeek V4 Pro`):** Pair GPT-side ablations (now complete across `GR-Reversible`, the 5-arm ladder, and the 4-tier `low/med/high/xhigh` Reasoning Effort Sweep) with DeepSeek-side `GR-Reversible`, core intervention arms, and a corresponding thinking/no-thinking effort comparison.
  3. **Plan A Zero-Self-Family Blind Judging:** Blinded evaluation of raw outputs (stripped of model/order/`C` labels) by **`opencode-go/hy4`** (Hunyuan family, 100% orthogonal to all 8 evaluated model families; gated by a 30-item hard-case pre-qualification check with $\kappa \ge 0.80$) as full main judge, **`gpt-6.1-terra`** (OpenAI Direct API, reporting GPT vs. non-GPT splits separately) as full cross-judge, and **120–150 double-blind human gold annotations** separating choice, epistemic calibration, and reverse confabulation.
  4. **Optional High-Leverage Controls:** Small-scale blind human baseline on `RR P1 (C0 vs. C2)` and a controlled source-monitoring mitigation probe.

---

## 4. Claim Boundaries & Integrity Checks

- **Scope.** The main table currently covers nine models from five families. Each history contributes multiple paired observations. The rules can miss a qualification or attach a plan to the wrong turn. The [four-module plan](docs/ACL_ROADMAP_AND_THEORETICAL_FRAMEWORK_20261211.md) keeps selection, historical direction, and support separate. DeepSeek-side ablations and independent dual-judge and human validation are pending.
- **Historical & Auxiliary Files:** Earlier `PDELang` pilot/manual records and `confirmatory-v1.0` artifacts remain documented in [`RESULTS.md`](RESULTS.md), [`METHODS.md`](METHODS.md), [`PROVENANCE.md`](PROVENANCE.md), and [`PHENOMENON_DISCOVERY.md`](PHENOMENON_DISCOVERY.md).

Run the static 14-check benchmark verification from the repository root (`Python 3.10+`, zero live LLM calls):

```text
python -X utf8 -B benchmark/pragmatic-uptake-v2.0/scripts/validate.py
```

*(The earlier `2026-11-11` `published/` archive files remain 100% byte-identical; its historical snapshot `published/FILE_MANIFEST.json` hashed earlier versions of `.gitignore` and root `README.md` before later project milestones.)*
