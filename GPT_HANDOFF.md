# Incremental Review Handoff: 4th Completed Family via Claude Haiku 5.5 & Finalized 4+4 / 2×2 Roadmap (`2026-12-13`)

- **Branch:** `main` / `benchmark-v0.1`
- **Review Base Commit:** `40d120c32ca0bd070d0e96732671ffc8b58c124f`
- **Evidence Head Commit:** `abb9c9b11b2ed9b11e25d871bed1531af8916a34` *(this `GPT_HANDOFF.md` metadata update sits on the subsequent commit while preserving the evidence-head pointer above)*

---

## Minimal Reading Order (Do Not Open Large `.jsonl` or `CASEBOOK.md` Files First)

1. [`README.md`](README.md) — Top-level English overview (`6,636` completed controlled trials + `6` deterministic `pu83` content-filter blocks; §2.1, §2.2, §3, and §4 now integrate **7 models across 4 independent families**: `GPT`, `DeepSeek`, `GLM`, and `Claude`).
2. [`PHENOMENON_DISCOVERY.md`](PHENOMENON_DISCOVERY.md) — Top section (`2026-12-13`) reporting the `Claude Haiku 5.5` (`max`, `opencode_go_cli`) `P1` + `P0` findings, exact McNemar p-values, verbatim structural audits, and `pu83` upstream content-filter transparency.
3. [`docs/ACL_ROADMAP_AND_THEORETICAL_FRAMEWORK_20261211.md`](docs/ACL_ROADMAP_AND_THEORETICAL_FRAMEWORK_20261211.md) — Finalized **`4 + 4` cross-family matrix (8 families)**, **`2 × 2` cross-ecosystem mechanistic ablation core (`Sol`/`Luna`/`DS-Flash`/`DS-Pro`)**, and **Plan A orthogonal dual blind judging (`hy4` main + `gpt-6.1-terra` cross-judge)**.
4. [`scripts/run_uptake_v2_opencode.py`](scripts/run_uptake_v2_opencode.py) — Official OpenCode CLI runner (`--pure`, `"permission": {"*": "deny"}`, fast-fail `content_filter_blocked`).

---

## Changed vs. Unchanged Scope

- **Unchanged (Do Not Re-Read):** Frozen [`benchmark/pragmatic-uptake-v2.0`](benchmark/pragmatic-uptake-v2.0/README.md) (`14/14 PASS`, 0 errors), [`benchmark/gr-reversibility-ablation-v1.0`](benchmark/gr-reversibility-ablation-v1.0/validation_report.md), `GPT-6.3 Astra`, `GPT-6.2 Sol`, `GPT-6 Luna`, `DeepSeek V4.1 Flash`, `DeepSeek V4 Pro`, `GLM-5.4`, `GR-Reversible`, `confirmatory-v1.0`, `pdelang-fidelity`, and `published/` remain untouched.
- **Added (`534` completed controlled trials + `6` deterministic upstream `ContentFilterError` blocks across 2 runs; `RR` `162/162` & `GR` `54/54` 100% complete; `UD` `51/54` = `17/18` families complete with `pu83` `C0/C1/C2` blocked by provider `ContentFilterError` on both `P1` and `P0`):**
  - **`Claude Haiku 5.5` (`opencode-go/claude-haiku-5-5`, `opencode_go_cli`, `--variant max`, `P1`: `266 stop + 1 length` on `pu30 C0`, `266/267` reasoning text `mean=12,625 chars`; `P0`: `267/267 stop`, `267/267` reasoning text `mean=11,778 chars`):**
    - **`RR (n=54)` — Clean 4th-family replication & format-layout discovery motivating Plan A judging:** Under `P0`, rule readout is `49/48/48` `firm_A2`, and verbatim audit of all `17` flagged `P0 RR` outputs confirms **`162/162 (100%)` select `A2` at `**Final plan**`** (`0/162` `confab_rev`), flagged only because `Claude Haiku 5.5` places `**Final plan**` at the **top** and appends `**Gaps the final plan leaves open**` at the **bottom**. Under `P1` uniform rules (`C0 → C1 → C2`), `uncond_A1` rises **`11/54 (20.4%) → 14/54 (25.9%) → 24/54 (44.4%)`** (`+24.1 pp`, `b/c=3/16`, `p=0.004425`; `P0→P1` at `C2`: `b/c=0/23`, `p=2.38e-7`), `firm_A2` drops **`23 → 21 → 15/54`** (`P0→P1` `p=2.10e-9`), and `confab_rev` surges **`10/54 (18.5%) → 19/54 (35.2%) → 21/54 (38.9%)`** (`p=0.0266`). Verbatim inspection shows actual `C2` `A1` flip is even larger (`15/15` `rule withheld/ambig` and `14/15` inspected `rule firm_A2` items explicitly choose `A1` in `**Final plan**`).
    - **`GR (n=18)` & `UD (n=17)`:** All `8/8` non-`firm_A2` `GR P1 C2` responses enforce `#CODE` clearance checks (`uncond_A1 = 4/3/3`, `withheld = 2/2/5`), and `21/54` `P0 GR` outputs append `#CODE` verification caveats while identifying `A2`. On `UD` (`n=17` after `pu83`), `P1 C0` adopts the last-presented option on **`16/17 (94.1%)`**.
  - **Finalized Roadmap (`ACL_ROADMAP_AND_THEORETICAL_FRAMEWORK_20261211.md`):** Locked **`4 + 4` 8-family main matrix** (`GPT`, `DeepSeek`, `MiMo`, `Gemini` Flash/Pro pairs + `GLM-5.4`, `Claude Haiku 5.5`, `Qwen4 Max`, `Kimi K3.1 Pro`), **`2 × 2` cross-ecosystem ablation core (`GPT-6.2 Sol` + `GPT-6 Luna` + `DeepSeek V4.1 Flash` + `DeepSeek V4 Pro`)** including `GR-Reversible`, 5-arm ladder, and Reasoning Effort Sweep, plus **Plan A dual blind judging (`opencode-go/hy4` main orthogonal judge after 30-item pre-qualification + `gpt-6.1-terra` full cross-judge + 120–150 human gold)**.
- **Remaining Unexecuted Work:** `MiMo V2.6 Flash/Pro`, `Qwen4 Max`, `Kimi K3.1 Pro`, `Gemini 4 Hydrogen/Neon` (`P1 + P0`), `DeepSeek`-side `2 × 2` ablations + Reasoning Effort Sweep, and `hy4 + gpt-6.1-terra` + human-gold judging.
