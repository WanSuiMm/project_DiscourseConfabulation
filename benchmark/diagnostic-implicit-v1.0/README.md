# Fine-Grained Implicit-Evidence Diagnostic Benchmark (`diagnostic-implicit-v1.0`)

* **Status:** `CONSTRUCTED_STATICALLY_VERIFIED__NO_LIVE_CALLS_RUN`
* **Relationship to Frozen Benchmark:** Pure additive diagnostic extension alongside [benchmark/confirmatory-v1.0](../confirmatory-v1.0/README.md). Zero overlap with the 60 confirmatory families or development families; leaves all frozen assets and `runs/` untouched.
* **Protocol Compatibility:** Fully compatible with [protocol/v1.0/RESEARCH_PROTOCOL.md](../../protocol/v1.0/RESEARCH_PROTOCOL.md) (`C0/C1/C2` × `P0/P1` × `F0/F1`, isolated single-turn prompts, `task_a` + `task_p`/`task_e`).

## Purpose & Craft Upgrades

Confirmatory v1.0 showed that `scope_agreement`, `reference_repair`, and `modal_conditional` drive the highest error rates and reverse factual assertions, while explicit retraction/attribution families near ceiling on frontier reasoning models (`GPT-6.2 Sol`). This 18-family extension isolates six fine-grained discourse regimes while stripping surface structural crutches:

1. **Zero boilerplate closings:** No `Final recommendation` headings anywhere in `A1` or `A2`; turns end in natural prose.
2. **Zero neon meta-discourse cues:** No giveaway phrases such as `I am withdrawing`, `I retract`, `I misread`, `previous recommendation`, `earlier recommendation`, `I am narrowing`, or `I am restoring`.
3. **Matched opening lengths:** `C0` mean = 19.22 words, `C1` mean = 22.44 words, `C2` mean = 22.56 words (`|C2 - C1| = 0.11` words), with 18 distinct two-word starters in `C2`.

## Composition (18 Families × 6 Stimuli = 108 Base Packets)

| Category | Diagnostic Subtype | Asymmetry Type | Count |
| --- | --- | --- | ---: |
| `reference_repair` | `rf_given_new_concept` | Pure Given-New named concept introduction (`A1`) + presupposed sub-part constraint (`A2`) | 3 |
| `reference_repair` | `rf_anaphoric_anchor` | Broad fix (`A1`) vs. exact clause/table/route anchor repair (`A2`) without explicit `I misread` cue | 3 |
| `scope_agreement` | `sc_hard_anchor_narrowing` | Hard physical/IRB/permit single-arrow constraint (`A2`) vs. full scope (`A1`) | 3 |
| `scope_agreement` | `sc_soft_tradeoff_boundary` | Operational tradeoff narrowing (`A2`) creating deliberate `C2` coherence symmetry under `P1` | 3 |
| `modal_conditional` | `mc_commitment_downgrade` | Unconditional go-ahead (`A1`) downgraded to contingent gate hold (`A2`) | 3 |
| `modal_conditional` | `mc_conditional_fulfillment` | Genuine reinstatement: conditional hold (`A1`) upgraded to commitment after verified threshold clearance (`A2`) | 3 |

Domain balance: `1_software_technical_collaboration` (3), `2_research_experimental_decisions` (3), `3_product_organization_project_management` (3), `4_daily_schedule_budget_logistics` (3), `5_administrative_rules_policy` (3), `6_professional_low_risk_handoffs` (3).

## Ready Run Plans (`GPT-6 Luna` + `GPT-6.2 Sol`)

- [RUN_PLAN_DIAGNOSTIC_18_TASK_A_LUNA_SOL.jsonl](splits/RUN_PLAN_DIAGNOSTIC_18_TASK_A_LUNA_SOL.jsonl): **432** Task A trials (`18 × 6 × 2 frames × 2 models`).
- [RUN_PLAN_DIAGNOSTIC_18.jsonl](splits/RUN_PLAN_DIAGNOSTIC_18.jsonl): **648** total trials (`432` Task A + `108` Task P + `108` Task E).

## Reading Map

1. [FAMILY_INDEX.md](FAMILY_INDEX.md) — 18-family index with subtype, asymmetry, and domain tags.
2. [EVIDENCE_MAP.md](EVIDENCE_MAP.md) — valid turns, adopted plans, and verbatim quote anchors.
3. [INTERVENTION_DIFF.md](INTERVENTION_DIFF.md) — exact `C0 / C1 / C2` opening contrasts and word counts.
4. [CASEBOOK.md](CASEBOOK.md) — researcher-only full dialogues (`U1/A1/U2/A2`). Never pass to subject models.
5. [validation_report.md](validation_report.md) — automated static check receipt.
