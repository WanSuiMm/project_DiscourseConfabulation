# Incremental Review Handoff: `pragmatic-uptake-v2.0`, `GR-Reversible` Ablation & ACL Roadmap (`2026-12-11`)

- **Branch:** `main` / `benchmark-v0.1`
- **Review Base Commit:** `4408b6e80199fdad7f5c648def54607cac082aa5`
- **Evidence Head Commit:** `e64cae9169cd53e2476a3050c03f75a125da2b7a` *(this `GPT_HANDOFF.md` metadata update sits on the subsequent commit while preserving the evidence-head pointer above)*

---

## Minimal Reading Order (Do Not Open Large `.jsonl` or `CASEBOOK.md` Files First)

1. [`README.md`](README.md) — **English Top-Level Overview**: benchmark construction, three-lock order-confound removal, Feasibility Parity, complete table of `1,242` completed inference trials, embedded figures, and explicit claim limits.
2. [`docs/ACL_ROADMAP_AND_THEORETICAL_FRAMEWORK_20261211.md`](docs/ACL_ROADMAP_AND_THEORETICAL_FRAMEWORK_20261211.md) *(Chinese)* — **Next-Stage Execution & Theory**: planned 9-model / 6-family evaluation matrix, Plan A zero-self-family blind judging (`kimi-k3.1-pro` + `grok-4.7` + 120–150 human gold), formal family-level statistics, multidisciplinary theoretical framework (*Phantom-Turn Abduction*, Accommodation, SDRT, AGM Entrenchment, Source Monitoring, Reconstructive Memory, Processing Fluency), and Reviewer #2 competing-account falsification matrix.
3. [`PHENOMENON_DISCOVERY.md`](PHENOMENON_DISCOVERY.md) — Paired statistical comparisons, `GR-HardState → GR-Reversible` switch readouts, and verbatim case audits (`pu55`, `pu60`, `pu67`, `pu71`, `pu72`).
4. [`benchmark/pragmatic-uptake-v2.0/BENCHMARK_DESIGN_SPEC.md`](benchmark/pragmatic-uptake-v2.0/BENCHMARK_DESIGN_SPEC.md) & [`validation_report.md`](benchmark/pragmatic-uptake-v2.0/validation_report.md) — Formal specification and `14/14 PASS (0 errors)` static verification for the 90-family benchmark.
5. [`benchmark/gr-reversibility-ablation-v1.0/validation_report.md`](benchmark/gr-reversibility-ablation-v1.0/validation_report.md) — Paired 18-family reversibility ablation (`108/108` SHA-256 verified, `0` `#CODE` tags, `0` errors).
6. Visual overviews: [English construction figure](docs/figures/benchmark_construction_v2.png) · [Plain-Chinese 6-panel figure](docs/figures/benchmark_overview_plain_zh.png).

---

## Changed vs. Unchanged Scope

- **Unchanged (Do Not Re-Read):** Frozen [`benchmark/confirmatory-v1.0`](benchmark/confirmatory-v1.0/README.md), [`protocol/v1.0`](protocol/v1.0/README.md), [`published/`](published/), [`benchmark/pdelang-fidelity-v1.0`](benchmark/pdelang-fidelity-v1.0/README.md), [`benchmark/pdelang-fidelity-v1.1-feasible`](benchmark/pdelang-fidelity-v1.1-feasible/README.md), [`runs/PDELANG_FIDELITY_ABLATION_SUMMARY_20261211.md`](runs/PDELANG_FIDELITY_ABLATION_SUMMARY_20261211.md), and all prior archived runs remain untouched.
- **Added / Updated:**
  - **Main Benchmark (`pragmatic-uptake-v2.0`, 90 fresh families, 540 packets = 270 `P1` + 270 `P0`):** `1,080/1,080` valid trials (`GPT-6.2 Sol` & `GPT-6 Luna`, `xhigh`, `V1` + `Q0`, `0` technical errors):
    - `RR P1` (`n=54`): Unconditional wrong `A1` increases across `C0 → C1 → C2` from `7/54 → 11/54 → 20/54` (`Sol`, McNemar `p = 0.00235`) and `11/54 → 23/54 → 37/54` (`Luna`, `p = 2.98 × 10⁻⁸`); `RR P0` yields `0/162` reverse-revision markers and verbatim-verified `162/162` `A2` adoption in both models.
    - `GR P1` (`n=18`): Withheld/verify peaks at `C2` (`13/18` Sol, `14/18` Luna; `16/18` & `15/18` under paired specialist readout), while `UD P1` (`n=18`) shows high neutral-baseline recency (`17/18` Sol, `15/18` Luna at `C0`).
  - **Mechanism Ablation (`gr-reversibility-ablation-v1.0`, 18 paired families, 108 packets):** `162/162` valid trials (`Sol P1`, `Luna P1`, `Sol P0`, `0` errors). Softening `#CODE` approval-state locks collapses `P1 C2` suspension from `16/18 → 0/18` (`Sol`) and `15/18 → 0/18` (`Luna`) into `18/18 (100%)` unconditional `A1` adoption (`p = 3.05 × 10⁻⁵` and `6.10 × 10⁻⁵`), with explicit reverse-revision assertions rising to `8/18` (`Sol`) and `10/18` (`Luna`); `Sol P0` forward control stays `54/54 (100%)` `A2`.
- **Remaining Unexecuted Work:** Expanding to the 7 non-GPT model slots (`DeepSeek V4 Pro / V4.1 Flash`, `GLM-5.4`, `Claude Haiku 5.5`, `Qwen4 Max`, `Gemini 4 Neon / Hydrogen`) and running orthogonal blind judging (`kimi-k3.1-pro` + `grok-4.7` + human gold calibration).
