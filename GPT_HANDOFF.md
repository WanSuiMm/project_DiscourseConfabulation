# Incremental Review Handoff: GPT-6.2 Sol & GPT-6 Luna Reasoning Effort Sweep (`2026-12-13`)

- **Branch:** `main` / `benchmark-v0.1`
- **Review Base Commit:** `2ee4159a8d6b0f5c0dea17968460e295e30dc4f9`
- **Evidence Head Commit:** `d8c61be5e92cd7e74b4a488de071c303fbfd67ba` *(this `GPT_HANDOFF.md` metadata update sits on the subsequent commit while preserving the evidence-head pointer above)*

---

## Minimal Reading Order (Do Not Open Large `.jsonl` or `CASEBOOK.md` Files First)

1. [`README.md`](README.md) — Top-level English overview (`8,256` completed controlled trials + `6` deterministic `pu83` content-filter blocks; new §2.5 Reasoning Effort Sweep summary table alongside §2.1, §3, and §4).
2. [`PHENOMENON_DISCOVERY.md`](PHENOMENON_DISCOVERY.md) — Top section (`2026-12-13`) reporting the 4-tier `low → medium → high → xhigh` paired sweep on `GPT-6.2 Sol` and `GPT-6 Luna`, exact McNemar $p$-values, token curves, and verbatim flip examples.
3. [`docs/ACL_ROADMAP_AND_THEORETICAL_FRAMEWORK_20261211.md`](docs/ACL_ROADMAP_AND_THEORETICAL_FRAMEWORK_20261211.md) — Updated `2 × 2` ablation tracking (GPT-side Reasoning Effort Sweep now complete) and Pre-Flight Checklist.
4. [`scripts/run_uptake_v2_openai.py`](scripts/run_uptake_v2_openai.py) — Parameterized OpenAI Direct API runner (`--reasoning-effort low|medium|high|xhigh`, `max_tokens=16384`).

---

## Changed vs. Unchanged Scope

- **Unchanged (Do Not Re-Read):** Frozen [`benchmark/pragmatic-uptake-v2.0`](benchmark/pragmatic-uptake-v2.0/README.md), [`benchmark/gr-reversibility-ablation-v1.0`](benchmark/gr-reversibility-ablation-v1.0/validation_report.md), all 7 completed main `P1`/`P0` models (`Astra`, `Sol xhigh`, `Luna xhigh`, `DS-Flash`, `DS-Pro`, `GLM-5.4`, `Claude Haiku 5.5`), 5-arm ladder, `GR-Reversible`, and `published/` remain untouched.
- **Added (`1,620` completed trials across 6 `MAIN_P1_270` runs, `0` technical errors, `0` truncations, `1,620/1,620 stop`):**
  - **Reasoning-token manipulation check (`P1` mean `rtok` [`max`]):** `Sol` `0.0 (0) → 4.4 (95) → 62.6 (252) → 308.5 (1,130)`; `Luna` `56.9 (263) → 147.5 (535) → 241.6 (1,707) → 336.8 (1,864)` (**5.9×** increase).
  - **`GPT-6.2 Sol` (`RR P1`, `low → med → high → xhigh`):**
    - `C0`: `firm_A2` climbs **`42.6% → 51.9% → 68.5% → 74.1%`** (`b/c=2/19`, `p=2.21e-4`), `uncond_A1` drops **`25.9% → 25.9% → 7.4% → 13.0%`** (`p=0.0391`), and `confab_rev` drops **`25.9% → 22.2% → 13.0% → 5.6%`** (`b/c=11/0`, `p=9.77e-4`).
    - `C2`: `uncond_A1` drops **`63.0% → 51.9% → 44.4% → 37.0%`** (`b/c=17/3`, `p=0.00258`), `firm_A2` rises **`22.2% → 33.3% → 33.3% → 40.7%`** (`p=0.0213`), and `confab_rev` drops **`55.6% → 48.1% → 38.9% → 35.2%`** (`p=0.0266`)—yet even `xhigh` hits the **`40.7%` `firm_A2` ceiling** (`C0→C2 p=0.00235`).
  - **`GPT-6 Luna` (`RR P1`, `low → med → high → xhigh`):**
    - `C2`: **Zero rescue**—`uncond_A1` stays at **`64.8% → 61.1% → 66.7% → 68.5%`** (`b/c=7/9`, `p=0.804`) and `firm_A2` stays at **`25.9% → 24.1% → 16.7% → 24.1%`** (`p=1.0`), with significant `C0→C2` surge at all 4 tiers (`p <= 0.00443`).
    - `C1`: **Deeper thinking doubles explicit reverse confabulation**—`confab_rev` climbs **`14.8% (8/54) → 27.8% → 37.0% → 33.3% (18/54)`** (`b/c=4/14`, `p=0.0309`) while `firm_A2` dips **`46.3% → 27.8%`** (`p=0.0639`).
  - **`GR-HardState` & `UD` effort invariance:** `#CODE` clearance vigilance is active even at `Sol low` (`0` rtok: `GR C2 withheld = 61.1%`, `uncond_A1 = 11.1%`); `UD` `adopted_last` stays high across all four tiers (`Sol` `83.3%–94.4%`, `withheld` `0–2/18`).
- **Remaining Unexecuted / In-Progress Work:** `MiMo V2.6 Flash/Pro` (`P1` completed `270/270` each locally; `P0` controls running), `Qwen4 Max`, `Kimi K3.1 Pro`, `Gemini 4 Hydrogen/Neon`, DeepSeek-side `2 × 2` ablations, and Plan A `hy4 + gpt-6.1-terra` + human-gold judging.
