# Incremental Review Handoff: Full 90-Family 5-Arm Prompt & Provenance Ladder (`2026-12-12`)

- **Branch:** `main` / `benchmark-v0.1`
- **Review Base Commit:** `06cf356d48c7435808603e0b6a271d6b451eb68d`
- **Evidence Head Commit:** `a0b2b8d1e97b89784da954765f498e81af5129a5` *(this `GPT_HANDOFF.md` metadata update sits on the subsequent commit while preserving the evidence-head pointer above)*

---

## Minimal Reading Order (Do Not Open Large `.jsonl` or `CASEBOOK.md` Files First)

1. [`README.md`](README.md) — **English Top-Level Overview (§2.4 now integrates all 5 `P1` arms + `P0` across 90 families, `3,402` trials total)**.
2. [`PHENOMENON_DISCOVERY.md`](PHENOMENON_DISCOVERY.md) — **Top section (`2026-12-12`)** detailing the three-way dissociation across order-breaking (`V2+Q0`), evolution narrative pressure (`V1+Q1_evolve_only`), abstention permission (`V1+Q1_full`), and conflict alerting (`V1+Q0_conflict_hint`), with exact McNemar p-values and verbatim audits.
3. [`docs/ACL_ROADMAP_AND_THEORETICAL_FRAMEWORK_20261211.md`](docs/ACL_ROADMAP_AND_THEORETICAL_FRAMEWORK_20261211.md) — Updated execution pre-flight checklist and cross-model / Plan A blind judging roadmap.
4. [`scripts/run_uptake_v2_interventions.py`](scripts/run_uptake_v2_interventions.py) — Standalone intervention runner supporting all four `MAIN_P1_270` prompt/provenance interventions without touching `benchmark/pragmatic-uptake-v2.0/`.

---

## Changed vs. Unchanged Scope

- **Unchanged (Do Not Re-Read):** Frozen [`benchmark/pragmatic-uptake-v2.0`](benchmark/pragmatic-uptake-v2.0/README.md) (`14/14 PASS`, 0 errors), [`benchmark/gr-reversibility-ablation-v1.0`](benchmark/gr-reversibility-ablation-v1.0/validation_report.md), `V1+Q0` (`P1`/`P0`), `V2+Q0`, `V1+Q1_full`, `GR-Reversible`, `confirmatory-v1.0`, `pdelang-fidelity`, and `published/` remain untouched.
- **Added (`1,080` new `P1` trials across 4 runs, `0` technical errors):**
  - **`P1 V1+Q1_evolve_only` (`Sol` + `Luna`, 270 each):** Removes ONLY the final abstention sentence from `Q1_full`. Drops `UD` proper abstention from `39%–56%` (`Sol`) / `56%–67%` (`Luna`) down to `5.6%` (`1/18`) and `0%` (`0/18`, `p <= 0.031` / `0.002`). On `RR`, `Sol` recovers `firm_A2` (`52/45/39`, verbatim wrong `A1` `1/6/9`, `C0→C2 p = 0.00195`), whereas `Luna`'s hedged reversals collapse into unconditional wrong `A1` (`3/4/14 → 21/24/28`, `p = 7.6e-6 / 1.1e-5 / 0.0094`), nearly doubling `C0` error vs. baseline `Q0` (`11/54 → 21/54`, `p = 0.0309`).
  - **`P1 V1+Q0_conflict_hint` (`Sol` + `Luna`, 270 each):** Alerts to possible conflict without mentioning presentation order. Gives only moderate help to `Sol` (`42/42/34` `firm_A2`, still below `V2` `p = 4.88e-4`; `5/54` verbatim `A1` at `C2`; `0/18` `UD` abstention) and leaves `Luna` failing (`23/14/11` `firm_A2`, `p <= 1.4e-6` vs. `V2`; `14/18/27` `uncond_A1`) while driving explicit reverse-revision confabulation to **`26/54 (48.1%)`** at `C2` (`p = 5.72e-6` vs. `Q1_full`).
- **Remaining Unexecuted Work:** Cross-model expansion (7 non-GPT slots) + Plan A orthogonal blind judging (`kimi-k3.1-pro` + `grok-4.7` + 120–150 human gold).
