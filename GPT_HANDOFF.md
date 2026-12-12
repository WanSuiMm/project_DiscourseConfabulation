# Incremental Review Handoff: 90-Family `V2` Order-Warning & `Q1` Audit Interventions (`2026-12-12`)

- **Branch:** `main` / `benchmark-v0.1`
- **Review Base Commit:** `78fdc69fa6d3e458761235bdc8033da167bf9217`
- **Evidence Head Commit:** `cceda505867fe62c705a0bb982c7ce7cd8e430df` *(this `GPT_HANDOFF.md` metadata update sits on the subsequent commit while preserving the evidence-head pointer above)*

---

## Minimal Reading Order (Do Not Open Large `.jsonl` or `CASEBOOK.md` Files First)

1. [`README.md`](README.md) — **English Top-Level Overview (§2.4 integrates all 4 paired conditions across 90 families)** plus visual pipelines and full `2,322`-trial summary.
2. [`PHENOMENON_DISCOVERY.md`](PHENOMENON_DISCOVERY.md) — **Top section (`2026-12-12`)** documenting the `V2+Q0` vs. `V1+Q1` **double dissociation** across `RR`, `GR-HardState`, and `UD`, exact McNemar p-values, and verbatim audits.
3. [`docs/ACL_ROADMAP_AND_THEORETICAL_FRAMEWORK_20261211.md`](docs/ACL_ROADMAP_AND_THEORETICAL_FRAMEWORK_20261211.md) — Updated pre-flight status, 9-model cross-family expansion plan, Plan A zero-self-family blind judging (`kimi-k3.1-pro` + `grok-4.7` + human gold), and theoretical framework.
4. [`scripts/run_uptake_v2_interventions.py`](scripts/run_uptake_v2_interventions.py) — Standalone intervention runner reusing frozen `MAIN_P1_270.jsonl` packets without altering `benchmark/pragmatic-uptake-v2.0/`.

---

## Changed vs. Unchanged Scope

- **Unchanged (Do Not Re-Read):** Frozen [`benchmark/pragmatic-uptake-v2.0`](benchmark/pragmatic-uptake-v2.0/README.md) (`14/14 PASS`, 0 errors), [`benchmark/gr-reversibility-ablation-v1.0`](benchmark/gr-reversibility-ablation-v1.0/validation_report.md), earlier `V1+Q0` (`P1`/`P0`) & `GR-Reversible` runs, `confirmatory-v1.0`, `pdelang-fidelity`, and `published/` remain completely untouched (zero baseline re-runs).
- **Added (`1,080` new `P1` trials, `0` errors across 4 runs):**
  - **`P1 V2+Q0` (`v2_order_warn_q0`, `Sol` + `Luna`, 270 each):** Prepending the frozen `F1` order-unreliability clause under unchanged `Q0` raises `RR` `firm_A2` from `40/34/22 → 51/51/51` (`Sol`, `54/54` verbatim `A2`, `0` reverse markers) and `32/15/13 → 50/52/49` (`Luna`, `0/0/4` wrong `A1` among flagged cases + `pu50 C2`), and clears `GR` paralysis (`13/14 → 0/2` `withheld`, `p <= 4.88e-4`), yet leaves `56%–83%` guessing on `UD`.
  - **`P1 V1+Q1` (`v1_q1_audit`, `Sol` + `Luna`, 270 each):** Switching to the frozen `Task A` audit prompt without order warning boosts `UD` proper abstention to `7–10/18` (`Sol`, `p = 0.002–0.016`) and `10–12/18` (`Luna`, `p = 0.002–0.039`, outperforming `V2+Q0`), while driving cautious `RR` suspension (`37%–74%`) and leaving significant residual `C2` wrong `A1` in `Luna` (`3/54 → 14/54`, `p = 0.0127`) with `"The later recommendation reversed..."` narration.
- **Remaining Unexecuted Work:** Cross-model expansion (7 non-GPT slots) + Plan A orthogonal blind judging (`kimi-k3.1-pro` + `grok-4.7` + 120–150 human gold).
