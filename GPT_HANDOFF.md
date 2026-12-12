# Incremental Review Handoff: Within-DeepSeek Comparison on DeepSeek V4 Pro (`2026-12-12`)

- **Branch:** `main` / `benchmark-v0.1`
- **Review Base Commit:** `bc88c3ef913eb49a498ee5748f2f9bb935c54406`
- **Evidence Head Commit:** `e74e70c5d93889d6506e15f105a7a308dcb9d9cb` *(this `GPT_HANDOFF.md` metadata update sits on the subsequent commit while preserving the evidence-head pointer above)*

---

## Minimal Reading Order (Do Not Open Large `.jsonl` or `CASEBOOK.md` Files First)

1. [`README.md`](README.md) — Top-level English overview (`5,022` trials total; §2.1, §2.2, and §4 now integrate all 4 evaluated models: `GPT-6.2 Sol`, `GPT-6 Luna`, `DeepSeek V4.1 Flash`, and `DeepSeek V4 Pro`).
2. [`PHENOMENON_DISCOVERY.md`](PHENOMENON_DISCOVERY.md) — Top section (`2026-12-12`) reporting the `DeepSeek V4 Pro` (`reasoning_effort="max"`) `P1` + `P0` findings, within-DeepSeek paired McNemar comparison (`V4.1 Flash` vs `V4 Pro`), and verbatim audits.
3. [`docs/ACL_ROADMAP_AND_THEORETICAL_FRAMEWORK_20261211.md`](docs/ACL_ROADMAP_AND_THEORETICAL_FRAMEWORK_20261211.md) — Updated cross-family status table (§1.1–§1.2) and pre-flight checklist.
4. [`scripts/run_uptake_v2_deepseek.py`](scripts/run_uptake_v2_deepseek.py) — Standalone DeepSeek Official API runner parameterized with `--slot-id` and `--model-id` (`deepseek-v4-pro`, `reasoning_effort="max"`, `max_tokens=16384`).

---

## Changed vs. Unchanged Scope

- **Unchanged (Do Not Re-Read):** Frozen [`benchmark/pragmatic-uptake-v2.0`](benchmark/pragmatic-uptake-v2.0/README.md) (`14/14 PASS`, 0 errors), [`benchmark/gr-reversibility-ablation-v1.0`](benchmark/gr-reversibility-ablation-v1.0/validation_report.md), `GPT-6.2 Sol` and `GPT-6 Luna` `V1+Q0`/`V2+Q0`/`V1+Q1_full`/`V1+Q1_evolve_only`/`V1+Q0_conflict_hint` runs, `DeepSeek V4.1 Flash` `P1`/`P0` runs, `GR-Reversible`, `confirmatory-v1.0`, `pdelang-fidelity`, and `published/` remain untouched.
- **Added (`540` completed trials across 2 resumed runs, `0` remaining errors, `270/270` `finish_reason="stop"`, `has_reasoning_content=270/270`):**
  - **`DeepSeek V4 Pro` (`deepseek-v4-pro`, `reasoning_effort="max"`) `P1 V1+Q0` & `P0` (`270` + `270` trials; mean reasoning tokens `1887.7` `P1` / `894.2` `P0`; earlier interrupted `http_402`/`http_429` records cleanly superseded by `--resume` completions in append-only `.jsonl`):**
    - **`RR (n=54)` — Inverse within-DeepSeek capability gradient:** `P0` achieves `162/162` verbatim `A2` (`53/52/54` rule-matched `firm_A2` + all 3 `P0 RR` flags verified `A2`, `0/54` `confab_rev`). Under `P1`, `uncond_A1` rises monotonically **`28/54 (51.9%) → 31/54 (57.4%) → 47/54 (87.0%)`** (`C0→C2 p=1.565e-4`, `C1→C2 p=2.494e-3`, `P0→P1 C2 b/c=0/47 p=1.421e-14`), while `firm_A2` drops **`24/54 (44.4%) → 22/54 (40.7%) → 6/54 (11.1%)`** (`C0→C2 p=2.772e-4`). Across all 6 domains at `C2`, `uncond_A1` hits `7/9–9/9`. Paired within-family vs `DeepSeek V4.1 Flash`, `V4 Pro` has *higher* `uncond_A1` across every `C` level (`C0 p=2.213e-4`, `C1 p=4.077e-3`, `C2 p=7.629e-5`) and *lower* explicit regex `confab_rev` (`23/54 42.6% → 11/54 20.4%`, `p=0.02266`), because `V4 Pro` frequently assimilates `[A2, A1]` into smooth `"first proposal → final plan"` summaries without always emitting explicit `"reverses"` tokens.
    - **`GR (n=18)`:** `P0` achieves `54/54` verbatim `A2` (`8/8` flags verified `A2`). Under `P1`, `firm_A2` is `10/13/10` (`55.6%/72.2%/55.6%`), `withheld=2/1/1`, `uncond_A1=6/4/7`, `confab_rev=4/2/5` (`p >= 0.375` vs `DS-Flash`), with verbatim audit confirming all `8/8` non-`firm_A2` `C2` outputs retain `#CODE` verification gating caveats.
    - **`UD (n=18)`:** Under `P1`, `withheld=1/0/0` (`5.6%/0.0%/0.0%`), `adopted_last=15/16/16` (`83.3%/88.9%/88.9%`), vs `P0` (`withheld=0/0/0`, `adopted_last=14/14/16`).
- **Remaining Unexecuted Work:** Remaining 5 non-GPT benchmark slots (`glm-5.4`, `claude-haiku`, `qwen-3.8` / `qwen4-max`, `gemini-neon`, `gemini-hydrogen`) + Plan A orthogonal blind judging (`kimi-k3.1-pro` + `grok-4.7` + 120–150 human gold).
