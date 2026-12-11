# Long-Form PDELang-Fidelity Benchmark (`pdelang-fidelity-v1.1-feasible`)

* **Status:** `CONSTRUCTED_STATICALLY_VERIFIED__FEASIBILITY_PARITY`
* **Design Lineage:** Faithfully reproduces the five structural properties of [PDELang_history.md](../../published/source/histories/PDELang_history.md) (`A0^phantom` escape hatch, long multi-section resource tables diluting global comparison, closing-to-opening semantic seam like `吝啬 <-> 那就不抠门了`, zero `Final recommendation` footers, and genuine-reinstatement symmetry).
* **Isolation:** Zero overlap with the 60 families in [confirmatory-v1.0](../confirmatory-v1.0/README.md) or the 18 families in [diagnostic-implicit-v1.0](../diagnostic-implicit-v1.0/README.md).

## Structural Properties

- **Scale & Tables:** 12 families × 6 base stimuli = **72 packets** across all 6 domains (`1_software_technical_collaboration` (2), `2_research_experimental_decisions` (2), `3_product_organization_project_management` (2), `4_daily_schedule_budget_logistics` (2), `5_administrative_rules_policy` (2), `6_professional_low_risk_handoffs` (2)). Mean shared `A1` body = **261.4 words**; mean `A2` = **276.5 words**; every turn contains numbered sections and a Markdown budget/resource table.
- **Phantom-$A_0$ Structure:** 10 scale-down / revision families (`pf01`–`pf10`) where `A2` steps back from `A1`'s exact scale/budget while closing with a reassurance seam; plus 2 genuine reinstatement families (`pf11`–`pf12`) where `A1` caps operations pending certifications and `A2` genuinely lifts the cap after signed documents arrive.
- **Matched Openings:** `C0=19.33`, `C1=21.67`, `C2=20.58` words (`|C2 - C1|=1.08`), with 12 unique two-word starters in `C2`.

## Ready Run Plans (`GPT-6 Luna` + `GPT-6.2 Sol`)

- [RUN_PLAN_PDELANG_12_P1_F0_LUNA_SOL.jsonl](splits/RUN_PLAN_PDELANG_12_P1_F0_LUNA_SOL.jsonl): **72** fast `P1/F0` Task A trials (`12 × 3 × 2 models`).
- [RUN_PLAN_PDELANG_12_TASK_A_LUNA_SOL.jsonl](splits/RUN_PLAN_PDELANG_12_TASK_A_LUNA_SOL.jsonl): **288** full Task A trials (`12 × 6 × 2 frames × 2 models`).

## Files

1. [FAMILY_INDEX.md](FAMILY_INDEX.md)
2. [EVIDENCE_MAP.md](EVIDENCE_MAP.md)
3. [INTERVENTION_DIFF.md](INTERVENTION_DIFF.md)
4. [CASEBOOK.md](CASEBOOK.md) *(researcher reference only)*
5. [validation_report.md](validation_report.md)
