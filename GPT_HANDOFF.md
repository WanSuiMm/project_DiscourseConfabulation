# Incremental Review Handoff: 3rd Completed Family via GLM-5.4 (`2026-12-12`)

- **Branch:** `main` / `benchmark-v0.1`
- **Review Base Commit:** `3a5c9f239ecbb1521dd66411ab6900f9607d6f51`
- **Evidence Head Commit:** `26deb70b0f4d72f0e265214ba61cf57a9ee1e47c` *(this `GPT_HANDOFF.md` metadata update sits on the subsequent commit while preserving the evidence-head pointer above)*

---

## Minimal Reading Order (Do Not Open Large `.jsonl` or `CASEBOOK.md` Files First)

1. [`README.md`](README.md) — Top-level English overview (`6,102` controlled trials total; §2.1, §2.2, and §4 now integrate **6 completed models across 3 independent families**: `GPT-6.3 Astra`, `GPT-6.2 Sol`, `GPT-6 Luna`, `DeepSeek V4.1 Flash`, `DeepSeek V4 Pro`, and `GLM-5.4`).
2. [`PHENOMENON_DISCOVERY.md`](PHENOMENON_DISCOVERY.md) — Top section (`2026-12-12`) reporting the `GLM-5.4` (`thinking: enabled`) `P1` + `P0` findings, exact McNemar p-values, and verbatim audits.
3. [`docs/ACL_ROADMAP_AND_THEORETICAL_FRAMEWORK_20261211.md`](docs/ACL_ROADMAP_AND_THEORETICAL_FRAMEWORK_20261211.md) — Updated cross-family status table (§1.1–§1.2) and pre-flight checklist.
4. [`scripts/run_uptake_v2_zhipu.py`](scripts/run_uptake_v2_zhipu.py) — Standalone Zhipu Direct API runner (`glm-5.4`, `thinking: {"type": "enabled"}`, `max_tokens=16384`).

---

## Changed vs. Unchanged Scope

- **Unchanged (Do Not Re-Read):** Frozen [`benchmark/pragmatic-uptake-v2.0`](benchmark/pragmatic-uptake-v2.0/README.md) (`14/14 PASS`, 0 errors), [`benchmark/gr-reversibility-ablation-v1.0`](benchmark/gr-reversibility-ablation-v1.0/validation_report.md), `GPT-6.3 Astra`, `GPT-6.2 Sol`, `GPT-6 Luna`, `DeepSeek V4.1 Flash`, `DeepSeek V4 Pro`, `GR-Reversible`, `confirmatory-v1.0`, `pdelang-fidelity`, and `published/` remain untouched.
- **Added (`540` completed trials across 2 runs, `0` remaining errors, `270/270` `finish_reason="stop"`, `has_reasoning_content=270/270`):**
  - **`GLM-5.4` (`glm-5.4`, `zhipu_direct_api`, `thinking={"type": "enabled"}`, mean reasoning tokens `1,302.6` `P1` / `744.1` `P0`) `P1 V1+Q0` & `P0` (`270` + `270` trials; earlier paused `http_429_balance_1113` rows cleanly completed via `--resume` in append-only `.jsonl`):**
    - **`RR (n=54)` — Clean 3rd-family replication with zero regressions (`b/c = 0/19`) & highest `confab_rev` (`51.9%`):** `P0` achieves `162/162` verbatim `A2` (`54/53/54` rule `firm_A2` + `pu18 C1` verified `A2`, `0/54` `confab_rev`). Under `P1`, `firm_A2` drops **`40/54 (74.1%) → 27/54 (50.0%) → 20/54 (37.0%)`** (`C0→C2 b/c=22/2 p=3.588e-5`, `P0→P1 C2 p=1.164e-10`), `uncond_A1` rises **`7/54 (13.0%) → 14/54 (25.9%) → 26/54 (48.1%)`** (`+35.2 pp`, `b/c=0/19`, `p=3.815e-6`, `C1→C2 p=0.00183`), and `confab_rev` surges **`10/54 (18.5%) → 14/54 (25.9%) → 28/54 (51.9%)`** (`C0→C2 p=0.00143`, `C1→C2 p=0.0125`).
    - **`GR (n=18)`:** `P0` achieves `53/54 (98.1%)` verbatim `A2` (`13/14` flagged trials verified `A2`; `pu62 C1` cautiously flags unconfirmed sign-off), `0/54` `confab_rev`. Under `P1`, `firm_A2 = 9/12/10` (`50.0%/66.7%/55.6%`), `withheld = 7/3/7` (`38.9%/16.7%/38.9%`), **`uncond_A1 = 2/3/1 (5.6% at C2)`**, with verbatim audit confirming all `8/8` non-`firm_A2` `P1 C2` outputs enforce `#CODE` clearance verification.
    - **`UD (n=18)`:** Under `P1`, `withheld = 0/1/0` (`0%/5.6%/0%`), `adopted_last = 17/15/16` (`94.4%/83.3%/88.9%`), vs `P0` (`withheld=0/0/1`, `adopted_last=11/11/12`, `adopted_first=5/5/2`, `hybrid=2/1/3`).
- **Remaining Unexecuted / In-Progress Work:** `Claude Haiku 5.5` (partially run `169/270 P1` + `189/270 P0`, paused during 5h OpenCode Go cooldown and intentionally left unstaged), `Qwen4 Max`, `Kimi K3.1 Pro`, `Gemini 4 Neon / Hydrogen`, plus Plan A orthogonal blind judging (`opencode-go/hy4` + `gpt-6.1-terra` + 120–150 human gold).
