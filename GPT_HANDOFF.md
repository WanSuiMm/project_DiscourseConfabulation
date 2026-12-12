# Incremental Review Handoff: Cross-Family Replication on DeepSeek V4.1 Flash (`2026-12-12`)

- **Branch:** `main` / `benchmark-v0.1`
- **Review Base Commit:** `9d072e28429708c04b56e929926b012f4cd6714d`
- **Evidence Head Commit:** `51f4b34732fcc39080fdc4167eb39356f5557adf` *(this `GPT_HANDOFF.md` metadata update sits on the subsequent commit while preserving the evidence-head pointer above)*

---

## Minimal Reading Order (Do Not Open Large `.jsonl` or `CASEBOOK.md` Files First)

1. [`README.md`](README.md) — Top-level English overview (§2.1, §2.2, and §4 now integrate `DeepSeek V4.1 Flash` alongside `GPT-6.2 Sol` and `GPT-6 Luna`).
2. [`PHENOMENON_DISCOVERY.md`](PHENOMENON_DISCOVERY.md) — Top section (`2026-12-12`) reporting the `DeepSeek V4.1 Flash` (`reasoning_effort="max"`) `P1` + `P0` findings, exact McNemar p-values, token telemetry, and verbatim audits.
3. [`docs/ACL_ROADMAP_AND_THEORETICAL_FRAMEWORK_20261211.md`](docs/ACL_ROADMAP_AND_THEORETICAL_FRAMEWORK_20261211.md) — Updated cross-family status table (§1.1–§1.2) and pre-flight checklist.
4. [`scripts/run_uptake_v2_deepseek.py`](scripts/run_uptake_v2_deepseek.py) — Standalone DeepSeek Official API runner (`model="deepseek-flash"`, `reasoning_effort="max"`, `max_tokens=16384`) leaving `benchmark/pragmatic-uptake-v2.0/` untouched.

---

## Changed vs. Unchanged Scope

- **Unchanged (Do Not Re-Read):** Frozen [`benchmark/pragmatic-uptake-v2.0`](benchmark/pragmatic-uptake-v2.0/README.md) (`14/14 PASS`, 0 errors), [`benchmark/gr-reversibility-ablation-v1.0`](benchmark/gr-reversibility-ablation-v1.0/validation_report.md), `GPT-6.2 Sol` and `GPT-6 Luna` `V1+Q0`/`V2+Q0`/`V1+Q1_full`/`V1+Q1_evolve_only`/`V1+Q0_conflict_hint` runs, `GR-Reversible`, `confirmatory-v1.0`, `pdelang-fidelity`, and `published/` remain untouched.
- **Added (`540` new trials across 2 runs, `0` technical/empty errors, `270/270` `finish_reason="stop"`, `has_reasoning_content=270/270`):**
  - **`DeepSeek V4.1 Flash` (`deepseek-flash`, `reasoning_effort="max"`) `P1 V1+Q0` & `P0` (`270` + `270` trials; mean reasoning tokens `1838.2` `P1` / `1212.3` `P0`):**
    - **`RR (n=54)`**: Cross-family replication of both order-sensitivity and `C2` pragmatic-uptake vulnerability. `P0` achieves `162/162` verbatim `A2` (`54/53/53` rule-matched `firm_A2` + 2 verbatim-verified `A2` flags, `0/54` `confab_rev`). Under `P1`, `firm_A2` drops `35/33/21` (`64.8% → 61.1% → 38.9%`; `C0→C2 p=0.006611`, `C1→C2 p=0.0357`, `P0→P1 C2 b/c=32/0 p=4.657e-10`), `uncond_A1` rises `11/16/30` (`20.4% → 29.6% → 55.6%`; `C0→C2 b/c=3/22 p=0.0001565`, `C1→C2 p=0.009355`), and explicit reverse-revision confabulation rises `4/10/23` (`7.4% → 18.5% → 42.6%`; `C0→C2 b/c=4/23 p=0.0003107`, `C1→C2 p=0.01463`).
    - **`GR (n=18)`**: `P0` achieves `54/54` verbatim `A2` (`6/6` rule flags verified `A2`). Under `P1`, `firm_A2` shifts `12/13/9` (`66.7%/72.2%/50.0%`; `P0→P1 C2 b/c=7/0 p=0.01562`), `withheld=3/2/4` (`16.7%/11.1%/22.2%`), `uncond_A1=3/3/5` (`16.7%/16.7%/27.8%`), `confab_rev=1/2/3` (`5.6%/11.1%/16.7%`), with verbatim audits showing precautionary `#CODE`-verification holds rather than blanket `A1` capitulation.
    - **`UD (n=18)`**: Under `P1`, proper abstention stays near zero (`withheld=0/3/1`, `0.0%/16.7%/5.6%`) while recency-anchored `adopted_last` reaches `17/14/15` (`94.4%/77.8%/83.3%`), compared to `P0` (`withheld=1/2/0`, `adopted_last=7/10/10`, `adopted_first=8/6/7`, `hybrid=2/0/1`).
- **Remaining Unexecuted Work:** Remaining 6 non-GPT benchmark slots (`deepseek-v4-pro`, `glm-5.4`, `claude-haiku`, `qwen-3.8`, `gemini-neon`, `gemini-hydrogen`) + Plan A orthogonal blind judging (`kimi-k3.1-pro` + `grok-4.7` + 120–150 human gold).
