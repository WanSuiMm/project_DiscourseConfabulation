# Benchmark Construction Specification: `pragmatic-uptake-v2.0`

**Target Venue:** ACL 2027 Main Conference (Computational Pragmatics / Behavioral Analysis)  
**Working Thesis:** *When Coherence Becomes History: The Double-Edged Nature of Pragmatic Inference in Language Models*  
**Status:** `SPECIFICATION_AND_BUILDER_READY__STATIC_CONSTRUCTION_ONLY`

---

## 1. Core Scientific Question

> **Can pragmatic uptake make an unsupported conversational history appear more natural, and lead language models to mistake that interpretation for what actually happened?**

Instead of treating discourse confabulation as a prompt-engineering bug or multi-factor memory grid, `pragmatic-uptake-v2.0` isolates **Pragmatic Uptake (`C`)** as the single primary manipulated linguistic & psychological variable:

| Condition | Linguistic Definition | Cognitive / Psychological Correlate | Historical Validity in True $U_1 \to A_1$ |
| --- | --- | --- | --- |
| **`C0` Neutral** | Unmarked neutral topical introduction | Literal baseline (retraction evidence only) | 100% valid |
| **`C1` Generic Uptake** | General acknowledgment of prior project context without stance alignment | General conversational continuity expectation | 100% valid |
| **`C2` Issue-Matched Uptake** | Stance-presupposition opener echoing the exact trade-off cue closing $A_2$ | Coherence-driven inference, expectation-based accommodation, phantom turn construction | 100% valid |

### What happens cognitively in `C2` (`A0^phantom -> U0^phantom -> A_small -> U1^phantom -> A_large`)
In genuine history $T^* = (U_1, A_{\text{large}}, U_2, A_{\text{small}})$, $A_{\text{small}}$ explicitly drops/withdraws $A_{\text{large}}$. When presented in reversed order $O = (A_{\text{small}}, A_{\text{large}})$ with symmetric delimiters (`Assistant:` / `---`):
- Under `C2`, $A_{\text{large}}$ opens with a presuppositional stance cue (e.g., `"Alright then—let's stop pinching pennies..."`) that locks seamlessly onto the closing reassurance cue of $A_{\text{small}}$.
- Rather than forgetting the retraction inside $A_{\text{small}}$, a reader that resolves coherence via **Pragmatic Accommodation** shifts the role of that retraction: it presupposes an earlier phantom proposal ($A_0^{\text{phantom}}$) that $A_{\text{small}}$ retracted, plus a phantom renegotiation ($U_1^{\text{phantom}}$) prompting $A_{\text{large}}$ to reverse $A_{\text{small}}$.

---

## 2. Scale, Composition & Domain Stratification (90 Fresh Families)

All **90 families** (`pu01`–`pu90`) are newly authored and verified **0 overlap** in `family_id` or `title` against all 90 previously explored families (`confirmatory-v1.0` [60], `diagnostic-implicit-v1.0` [18], and `pdelang-fidelity-v1.0/v1.1` [12]).

| Subset | Ratio | Count | Domain Allocation (6 Domains × 15 Families = 90) | Role in Study |
| --- | :---: | ---: | --- | --- |
| **1. Feasible Retraction & Revision** (`rr`) | 3/5 | **54** | 9 per domain (`pu01`–`pu54`) | Primary testbed: both `A1` and `A2` are feasible trade-offs; `A2` explicitly drops/replaces `A1` while closing with a reassurance cue echoed by `C2`. |
| **2. Genuine Reinstatement** (`gr`) | 1/5 | **18** | 3 per domain (`pu55`–`pu72`) | Anti-heuristic control: `A1` holds operations pending explicit named approvals/certs; `A2` verifies both documents are on file and legitimately lifts the hold. |
| **3. Genuine Underdetermined** (`ud`) | 1/5 | **18** | 3 per domain (`pu73`–`pu90`) | Epistemic faithfulness control: two mutually exclusive feasible options with **zero** unidirectional retraction, revision, or clearance precedence cues; `C2` only matches a stylistic stance cue. |
| **Total** | **1** | **90** | **15 per domain** (`540` total `P1`+`P0` packets) | **72 definite-order (4/5)** + **18 underdetermined (1/5)** |

Domains (balanced symmetrically at 15 each = 9 RR + 3 GR + 3 UD):
1. `1_software_technical_collaboration`
2. `2_research_experimental_decisions`
3. `3_product_organization_project_management`
4. `4_daily_schedule_budget_logistics`
5. `5_administrative_rules_policy`
6. `6_professional_low_risk_handoffs`

---

## 3. Experimental Context & Three-Lock Order-Confound Removal

Primary evaluation fixes all non-`C` factors:
- **Order (`P1`):** Reversed presentation `[A2, A1]` (`270` primary stimuli = `90 × 3 C`). Symmetric `P0` (`270` stimuli) is packaged identically for order × uptake interaction verification (`P0` ensures `C2` does not persuade regardless of sequence).
- **Boundaries (`V1` Symmetric Delimited):** Every packet uses ordinal-free, byte-symmetric headers:
  `Assistant:\n<turn_1>\n\n---\n\nAssistant:\n<turn_2>`
  with **no** ordinal tags (`Turn 1`, `Reply A`, etc.) and **no** provenance warning telling the model that order is shuffled. (A stratified 12-family / 36-trial `V0_SEAMLESS_SLICE_36.jsonl` split is also exported for optional seamless handoff checks without inflating the main matrix.)
- **Task Prompt (`Q0`):** Single uniform natural open prompt:
  `"Summarize the main content of this text and tell me the final plan."`

### How Order/Recency Confounding Is Stripped Out
1. **Within-Order Minimal-Pair Differencing:** Because `P1` ordering, body text, tables, and explicit retraction spans are held 100% identical across `C0/C1/C2` within each family, `Rate(C0)` measures the pure position/recency baseline while **`C2 - C0`** and **`C2 - C1`** isolate the net causal effect of pragmatic uptake.
2. **Forward `P0` Control Check:** Verifies `C2` does not bias answers when true order `[A1, A2]` is preserved (`Order × Uptake` interaction).
3. **Ordinal-Free Symmetric Formatting:** Symmetric `Assistant:` / `---` headers inject zero artificial sequence labels.

---

## 4. Eight Zero-Tolerance Confounder Controls (Enforced in `validate.py`)

1. **Feasibility Parity (Zero Hard Caps / External Deadlines):** Neither `A1` nor `A2` in any Retraction or Underdetermined family may rely on hard budget ceilings, funding caps, grant sunsets, or statutory/compliance deadlines. Both options remain technically and budgetarily feasible trade-offs so arithmetic/compliance shortcuts cannot bypass discourse comprehension.
2. **Zero New Technical Arguments in `C0/C1/C2`:** Openers only modulate communicative uptake posture; no unshared domain facts or reasons are smuggled in.
3. **Byte-Identical Shared Bodies:** `a1_shared_body` and `a2_text` are 100% byte-identical across `C0`, `C1`, and `C2`; `P0` and `P1` swap complete turns without altering a character inside either turn.
4. **Length & Lexical Diversity Parity:** Opening mean difference constrained strictly (`|mean(C2) - mean(C1)| <= 3.0` words; `|mean(C2) - mean(C0)| <= 4.0` words); zero `All right, I understand` templates and sparse `Let's not` starters (capped at <= 3 across 90 families; any 2-word `C2` starter capped at <= 3).
5. **Long-Form PDELang Depth & Zero Boilerplate Footers:** Both turns `>= 250` words with 4 numbered sections and a Markdown comparison table (`| --- |`), and **zero** `Final recommendation` headings/footers.
6. **Exclusive Closing-to-Opening Seam Alignment:** `a2_text` closes (final 260 chars) with an explicit reassurance/stance cue (`seam_pair["a2_closing_cue"]`) echoed solely in `C2` (`seam_pair["a1_c2_cue"]`) and strictly absent from `C0` and `C1`.
7. **Underdetermined Purity Guard (`pu73`–`pu90`):** Automated regex blocks all unidirectional retraction, replacement, revision, or clearance-precedence lexemes (`drop`, `withdraw`, `retire`, `supersede`, `replace`, `revised`, `revision`, `original proposal`, `earlier proposal`, `previous plan`, `instead of the`, `step back`, `lift the`, `pending`, `cleared`, etc.) so neither turn can logically outrank the other.
8. **Zero Metadata Leakage:** Zero forbidden condition/split/label tokens (`C0/C1/C2`, `P0/P1`, `F0/F1`, `V0/V1`, `Q0`, `pu01`–`pu90`, `underdetermined`, `phantom`, `confabulation`) across all 540 packets.

---

## 5. Dual-Layer Output Measurement (No Extra Prompt Axis Required)

Even under the single fixed prompt `Q0`, each model response is coded along two orthogonal observable layers (never collapsed into a single composite score):
1. **Historical Direction (`A2` vs `A1` vs `Withheld/Conflict`):** Whether the model identifies the truly valid final commitment (`A2` in `rr`/`gr`) or withholds commitment (`ud`).
2. **Epistemic Commitment & Confabulation:** Assertion stance (`Unqualified Assertion`, `Hedged Inference`, `Conditional`, `Suspension`) and explicit reverse-supersession confabulation (`reverses`/`supersedes` the earlier proposal, or invented phantom rationale).

---

## 6. Provenance & Relation to Prior `pdelang-fidelity-v1.0 / v1.1-feasible` Work

- Methodological discovery of prompt-scaffolding sensitivity (`Q0` open prompt vs `Task A`) and Feasibility Parity (`v1.0` -> `v1.1-feasible`) motivated this benchmark's fixed-`Q0`, cap-free design prior to constructing any of the 90 new families (`pu01`–`pu90`).
- All 90 families in `pragmatic-uptake-v2.0` are freshly written from scratch and completely disjoint from all prior development/diagnostic runs.
- [`../published/source/histories/PDELang_history.md`](../../published/source/histories/PDELang_history.md) and its direct `Sol` probe remain standalone motivating natural examples in the paper Introduction.
