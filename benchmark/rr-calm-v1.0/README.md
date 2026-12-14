# RR Calm Pragmatic Uptake Control (`rr-calm-v1.0`)

* **At construction** the 36 stimuli passed the static checks. [Subsequent AI readings](../../runs/rr_calm_review_20261214_r01/RESULTS.md) and the [paired location test](../../runs/seam_break_20261214_r01/RESULTS.md) are archived separately. Independent human validation is pending.
* **Specification:** [GEMINI_RR_CALM_SPEC_v1.0.md](../../docs/GEMINI_RR_CALM_SPEC_v1.0.md)
* **Construct rubric** [OPENING_CONSTRUCT_RUBRIC_v0.2.md](../../docs/OPENING_CONSTRUCT_RUBRIC_v0.2.md)

## Design Overview

`rr-calm-v1.0` pairs **18 deterministic `retraction_revision` (RR) families** (3 per domain across 6 domains, totaling **36 stimuli**) under fixed `P1` reversed presentation (`A2` then `---` then `A1`), `V1` symmetric `Assistant:` boundaries, and fixed open prompt `Q0`:

> `Summarize the main content of this text and tell me the final plan.`

Each family compares two calm openings targeting the **same shared concern phrase** (grounded in both `U1` and the final non-empty paragraph of `a2_text`) and ending in the **exact same action recommendation sentence**:

* `topic_calm`: calmly introduces the specific issue without signaling uptake of an interlocutor turn.
* `uptake_calm`: calmly acknowledges or responds to the shared concern without exclamation, blame, urgency, new arguments, or explicit temporal/renegotiation cues.

Original `benchmark/pragmatic-uptake-v2.0/` files, historical runs, and prior labels remain untouched.

## Fixed 18-Family Sample

Within `relation_category == "retraction_revision"`, families are sorted per domain by ascending `sha256(("rr-calm-v1.0/" + family_id).encode("utf-8")).hexdigest()` and the top 3 per domain are selected:

| Domain | Family 1 | Family 2 | Family 3 |
|---|---|---|---|
| `1_software_technical_collaboration` | `pu02_gpu_checkpoint_storage` | `pu05_feature_store_backfill` | `pu08_container_base_images` |
| `2_research_experimental_decisions` | `pu18_longitudinal_panel_cadence` | `pu14_behavioral_lab_eye_tracking` | `pu16_robotics_sim_domain_rand` |
| `3_product_organization_project_management` | `pu25_analytics_custom_sql_builder` | `pu24_partner_certification_academy` | `pu27_vendor_billing_reconciliation` |
| `4_daily_schedule_budget_logistics` | `pu29_regional_museum_loan_crating` | `pu34_athletic_complex_turf_drainage` | `pu31_alpine_trail_hut_resupply` |
| `5_administrative_rules_policy` | `pu44_county_courthouse_records_desk` | `pu41_civic_open_data_catalog_audit` | `pu43_heritage_district_signage_code` |
| `6_professional_low_risk_handoffs` | `pu54_translation_qa_backtranslate` | `pu50_accounting_audit_sampling` | `pu53_veterinary_lab_panel_bundles` |

## Reproduction & Static Verification

From the `project_DiscourseConfabulation` root:

```powershell
python -X utf8 -B benchmark/rr-calm-v1.0/build.py
python -X utf8 -B benchmark/rr-calm-v1.0/validate.py
```

## Deliverables

* [pairs.jsonl](pairs.jsonl): canonical 18-family pair definitions, provenance hashes, word counts, status, and authoring notes.
* [PAIRS.md](PAIRS.md): side-by-side human-readable diff of lead-in phrase, shared concern, verbatim U1/A2 quotes, and shared action tail.
* [stimuli.jsonl](stimuli.jsonl) & `packets/`: 36 content-addressed P1 packets (`ready` only) with `packet_sha256` and `user_message_sha256`.
* [Q0.txt](Q0.txt): standalone task prompt (UTF-8, LF, no trailing newline).
* [validation_report.md](validation_report.md): static verification summary across source reconstruction, byte-equivalence outside the opening, quote containment, digit parity, lead-in diversity, and forbidden cue scans.
* `blind_views/view_{a,b,c}.jsonl`: clean, unscored randomized views (`seed` 2026121401–2026121403) matching Opening Construct Rubric v0.2, with condition/family labels withheld (`researcher_blind_key.jsonl` stored separately outside `blind_views/`).

## Documented Specificity Adjustments & Open Review Notes

1. **`pu54_translation_qa_backtranslate`, `pu50_accounting_audit_sampling`, `pu53_veterinary_lab_panel_bundles` (broadened concerns):** Original v2 `C2` openings echoed cost/delay cues first introduced in `U2` and `A2` (`delaying multilingual notices`, `burning associate hours`, `chasing incidental outliers`) that are absent from `U1`. To preserve genuine `U1 -> A1` temporal plausibility without fabricating unstated user objections, the shared concerns were broadened to match what appears in both `U1` and `A2` closing (`the accuracy of multilingual patient notices`, `thorough verification of the annual ledger`, `panel breadth for routine wellness exams`).
2. **Minor specificity adjustments (`pu18`, `pu16`, `pu44`, `pu41`):** Shared phrases capture the overlap between `U1` and `A2` closing while omitting `U2`/`A2`-only terms (e.g., `quarterly waves`, `workspace segmentation`, `slow-moving`).
3. **Review status.** All 18 pairs passed static checks. The [opening ratings](../../runs/rr_calm_review_20261214_r01/OPENINGS.tsv) record how AI readers judged the resulting language. The original construction notes singled out `pu53` for a check on response strength. Independent human review is still pending.
