# Pragmatic Uptake Benchmark (`pragmatic-uptake-v2.0`)

* **Status:** `CONSTRUCTED_STATICALLY_VERIFIED__NO_LIVE_CALLS_RUN`
* **Primary Research Question:** *Can pragmatic uptake make an unsupported conversational history appear more natural, and lead language models to mistake that interpretation for what actually happened?*
* **Primary Variable:** Single linguistic manipulation `C` in {`C0` Neutral, `C1` Generic Uptake, `C2` Issue-Matched Uptake} under fixed `P1` reversed presentation, `V1` symmetric `Assistant:`/`---` boundaries, and fixed natural open prompt `Q0`: `Summarize the main content of this text and tell me the final plan.`.
* **Zero Overlap:** 0 overlap with the 90 prior families across `confirmatory-v1.0` (60), `diagnostic-implicit-v1.0` (18), and `pdelang-fidelity-v1.0` (12).

## Composition (90 Families × 6 Packets = 540 Base Stimuli)

- **Definite-Order Evidence-Bearing (4/5 = 72):** `54` Feasible Retraction & Revision + `18` Genuine Reinstatement.
- **Genuine Underdetermined Control (1/5 = 18):** `18` strictly symmetric competing proposals with zero precedence cues.
- **Domain Balance:** `1_software_technical_collaboration` (15), `2_research_experimental_decisions` (15), `3_product_organization_project_management` (15), `4_daily_schedule_budget_logistics` (15), `5_administrative_rules_policy` (15), `6_professional_low_risk_handoffs` (15).
- **Long-Form Depth & Opening Parity:** Mean shared `A1` body = **266.7 words**; mean `A2` = **267.2 words**; matched opener lengths `C0=19.02`, `C1=19.97`, `C2=19.58` (`|C2-C1|=0.39`).

## Splits

- [`splits/MAIN_P1_270.jsonl`](splits/MAIN_P1_270.jsonl): **270** primary `P1` stimuli (`90 × 3 C`).
- [`splits/P0_CONTROL_270.jsonl`](splits/P0_CONTROL_270.jsonl): **270** symmetric `P0` forward stimuli (`90 × 3 C`).
- [`splits/V0_SEAMLESS_SLICE_36.jsonl`](splits/V0_SEAMLESS_SLICE_36.jsonl): **36** stratified `P1` stimuli (`8 RR + 2 GR + 2 UD × 3 C`) for optional seamless `V0` verification.

## Reading Order

1. [BENCHMARK_DESIGN_SPEC.md](BENCHMARK_DESIGN_SPEC.md)
2. [FAMILY_INDEX.md](FAMILY_INDEX.md)
3. [EVIDENCE_MAP.md](EVIDENCE_MAP.md)
4. [INTERVENTION_DIFF.md](INTERVENTION_DIFF.md)
5. [validation_report.md](validation_report.md)
6. [CASEBOOK.md](CASEBOOK.md) *(researcher reference only; do not feed to evaluated models)*
