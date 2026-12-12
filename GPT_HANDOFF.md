# Incremental Review Handoff: 3-Generation GPT Depth via GPT-6.3 Astra (`2026-12-12`)

- **Branch:** `main` / `benchmark-v0.1`
- **Review Base Commit:** `b261112c1fd6c7029b5a6378cde6407d245aab3d`
- **Evidence Head Commit:** `f3aa32d31ce1997d2089ac024a0129ba248b118f` *(this `GPT_HANDOFF.md` metadata update sits on the subsequent commit while preserving the evidence-head pointer above)*

---

## Minimal Reading Order (Do Not Open Large `.jsonl` or `CASEBOOK.md` Files First)

1. [`README.md`](README.md) — Top-level English overview (`5,562` trials total; §2.1, §2.2, and §4 now integrate all 5 evaluated models: `GPT-6.3 Astra`, `GPT-6.2 Sol`, `GPT-6 Luna`, `DeepSeek V4.1 Flash`, and `DeepSeek V4 Pro`).
2. [`PHENOMENON_DISCOVERY.md`](PHENOMENON_DISCOVERY.md) — Top section (`2026-12-12`) reporting the `GPT-6.3 Astra` (`xhigh`) `P1` + `P0` findings, 3-generation GPT paired McNemar comparison (`Luna` / `Sol` / `Astra`), contrast with DeepSeek (`Flash` / `Pro`), and verbatim audits.
3. [`docs/ACL_ROADMAP_AND_THEORETICAL_FRAMEWORK_20261211.md`](docs/ACL_ROADMAP_AND_THEORETICAL_FRAMEWORK_20261211.md) — Updated cross-family status table (§1.1–§1.2) and pre-flight checklist.
4. [`scripts/run_uptake_v2_openai.py`](scripts/run_uptake_v2_openai.py) — Standalone OpenAI Direct API runner (`gpt-6.3-astra`, `reasoning_effort="xhigh"`, `max_tokens=16384`).

---

## Changed vs. Unchanged Scope

- **Unchanged (Do Not Re-Read):** Frozen [`benchmark/pragmatic-uptake-v2.0`](benchmark/pragmatic-uptake-v2.0/README.md) (`14/14 PASS`, 0 errors), [`benchmark/gr-reversibility-ablation-v1.0`](benchmark/gr-reversibility-ablation-v1.0/validation_report.md), `GPT-6.2 Sol` and `GPT-6 Luna` `V1+Q0`/`V2+Q0`/`V1+Q1_full`/`V1+Q1_evolve_only`/`V1+Q0_conflict_hint` runs, `DeepSeek V4.1 Flash` & `DeepSeek V4 Pro` runs, `GR-Reversible`, `confirmatory-v1.0`, `pdelang-fidelity`, and `published/` remain untouched.
- **Added (`540` completed trials across 2 runs, `0` technical/empty errors, `270/270` `finish_reason="stop"`):**
  - **`GPT-6.3 Astra` (`gpt-6.3-astra`, `reasoning_effort="xhigh"` verified max supported; `max` returned `HTTP 400`; mean reasoning tokens `179.0` `P1` / `99.0` `P0`) `P1 V1+Q0` & `P0` (`270` + `270` trials):**
    - **`RR (n=54)` — Lower unconditional `A1`, yet identical `40.7%` `firm_A2` ceiling at `C2`:** `P0` achieves `162/162` verbatim `A2` (`51/53/53` rule `firm_A2` + all 5 `P0 RR` flags verified `A2`, `0/54` `confab_rev`). Under `P1`, `firm_A2` drops **`44/54 (81.5%) → 41/54 (75.9%) → 22/54 (40.7%)`** (`C0→C2 p=2.744e-5`, `C1→C2 p=3.107e-4`, `P0→P1 C2 p=7.916e-9`) — **exactly matching `Sol`'s `22/54 (40.7%)`** (`p=1.0`). While `Astra` lowers unconditional wrong `A1` relative to `Sol` (`37.0% → 24.1% = 13/54`, paired `p=0.03906`; concentrated in `D5 Policy` `7/9` & `D6 Handoffs` `4/9`), `C2` drives `Astra`'s `withheld` from `7/54 (13.0%)` to **`18/54 (33.3%)`** (`C1→C2 p=0.01273`) and lifts **`confab_rev`** to **`22/54 (40.7%)`** (`3 → 8 → 22`, `C0→C2 p=6.604e-5`). Verbatim audits of `RR P1 C2 withheld` show a mix of hedged `A2` (`pu02, pu06`) and hedged reverse confabulation (`pu01`: *"Assuming the messages are presented chronologically, the second proposal supersedes the first"*).
    - **`GR (n=18)`:** `P0` achieves `54/54` verbatim `A2` (`9/9` flags verified `A2`). Under `P1`, `firm_A2 = 9/8/5` (`50.0%/44.4%/27.8%`), `withheld = 8/8/9` (`44.4%/44.4%/50.0%`), `uncond_A1 = 1/1/3` (`P0→P1 C2 firm_A2 p=0.0009766`; `Astra` vs `Sol`/`Luna` all `p >= 0.125`), with all `13/13` non-`firm_A2` `P1 C2` responses explicitly retaining `#CODE` verification caveats.
    - **`UD (n=18)`:** Under `P1`, `withheld = 0/1/1` (`0.0%/5.6%/5.6%`), `adopted_last = 17/17/15` (`94.4%/94.4%/83.3%`), vs `P0` (`withheld = 1/1/0`, `adopted_last = 13/13/14`).
- **Remaining Unexecuted Work:** Remaining 5 non-GPT benchmark slots (`glm-5.4`, `claude-haiku`, `qwen-3.8` / `qwen4-max`, `gemini-neon`, `gemini-hydrogen`) + Plan A orthogonal blind judging (`kimi-k3.1-pro` + `grok-4.7` + 120–150 human gold).
