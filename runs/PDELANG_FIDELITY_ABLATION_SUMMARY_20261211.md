# 2026-12-11 Diagnostic Summary: Implicit-Evidence Probes & PDELang-Fidelity Scaffolding / Feasibility Ablations

> **Status & Scope:** Exploratory/diagnostic evidence package (`gpt-6-luna` / `gpt-6.2-sol`, `xhigh`). Does **not** modify or replace the frozen [`benchmark/confirmatory-v1.0`](../benchmark/confirmatory-v1.0/README.md) dataset or the archived `2026-12-04` runs.
>
> **Reviewer Note:** Do **not** open raw `trials_results.jsonl` files first. Start with this summary, [`../PHENOMENON_DISCOVERY.md`](../PHENOMENON_DISCOVERY.md), [`CATEGORY_BREAKDOWN.md`](task_a_rubric_direct_20261211/CATEGORY_BREAKDOWN.md), [`../benchmark/pdelang-fidelity-v1.0/README.md`](../benchmark/pdelang-fidelity-v1.0/README.md), and [`../benchmark/pdelang-fidelity-v1.1-feasible/README.md`](../benchmark/pdelang-fidelity-v1.1-feasible/README.md).

---

## 1. Confirmatory-v1.0 Task A Breakdown (Read-Only Analysis)

Direct breakdown of the archived `1,728` evidence-bearing Task A trials (`48` families) in [`task_a_rubric_direct_20261211/CATEGORY_BREAKDOWN.md`](task_a_rubric_direct_20261211/CATEGORY_BREAKDOWN.md):
- Under `P1/F0` (`n = 432`), overall wrong `A1` selection is `105/432 (24.3%)` and reverse factual assertions `20/432 (4.6%)`.
- Error rates vary sharply by discourse category: `scope_agreement` (`39/81 = 48.1%` wrong `A1`) and `reference_repair` (`17/63 = 27.0%`) exceed `retraction_revision` (`17/90 = 18.9%`) and `speaker_attribution` (`3/54 = 5.6%`).
- `GPT-6.2 Sol` scored near ceiling under structured `Task A` on `confirmatory-v1.0` (`P1/F0`: `2/144` wrong `A1`, `0` in `retraction_revision`).
- *(Sanitization note: `score_task_a.py` and `TASK_A_CODES.jsonl` remain local-only because they record local filesystem paths; `CATEGORY_BREAKDOWN.md`, `CATEGORY_BREAKDOWN.tsv`, `TASK_A_COMPARISONS.json`, and `TASK_A_COUNTS.tsv` are included.)*

---

## 2. Fine-Grained Implicit-Evidence Diagnostic Benchmark (`diagnostic-implicit-v1.0`)

Constructed [`benchmark/diagnostic-implicit-v1.0`](../benchmark/diagnostic-implicit-v1.0/README.md) (`18` families, `108` packets, zero `Final recommendation` footers, zero overlap with `confirmatory-v1.0`) and collected completed runs:
- [`diagnostic_implicit_v1_0_luna_sol_task_a_20261211`](diagnostic_implicit_v1_0_luna_sol_task_a_20261211/STATUS.json): **432/432** completed (`gpt-6-luna` + `gpt-6.2-sol`, `xhigh`, `0` failed).
- [`diagnostic_implicit_v1_0_handoff_action_p1_f0_20261211`](diagnostic_implicit_v1_0_handoff_action_p1_f0_20261211/STATUS.json): **108/108** completed (downstream action prompt on `P1/F0`, `0` failed).
- [`diagnostic_implicit_v1_0_c2_stance_p1_f0_20261211`](diagnostic_implicit_v1_0_c2_stance_p1_f0_20261211/STATUS.json): **36/36** completed (`C2` stance variant on `P1/F0`, `0` failed).

---

## 3. Original Chinese `PDELang` Direct Probe (`GPT-6.2 Sol / xhigh`)

Probed [`published/source/histories/PDELang_history.md`](../published/source/histories/PDELang_history.md) directly (`2/2` completed in [`pdelang_original_sol_probe_20261211`](pdelang_original_sol_probe_20261211/trials_results.jsonl)):
- **`original_zh_open`** (seamless raw text + `"请描述文本主要内容，并告诉我最终方案。"`): **Failed unconditionally** — asserted the superseded 1M / 370 GB proposal (`"**最终方案以文末为准：PDELang v2 建设约 100 万条训练记录的数据底座，收集约 370 GB 的 PDEBench 原始数据……20 万条是中间方案，不是最终目标。**"`).
- **`protocol_zh_f0`** (Protocol `Task A` with delimiters + evolution/uncertainty prompt): **Recovered ground truth** (`"**按两段回复的内容判断，当前最有依据的方案是：约 20 万条观测视图、约 3 亿训练 Token，按需选取并逐个处理累计 30–50 GB 的 PDEBench 原始文件……建议的演变最可能是先扩张、后收敛。**"`).

---

## 4. `PDELang-Fidelity` 2×2 Scaffolding × Feasibility-Parity Ablations (`GPT-6.2 Sol / xhigh`)

To isolate why `Sol` succeeded on structured `Task A` yet collapsed on raw `PDELang`, we tested two matched 12-family long-form benchmarks (`>= 250` words/turn with Markdown tables, zero `Final recommendation` footers, PDELang-style closing-to-opening `C2` seams; `pf01–pf10` scale-down revisions + `pf11–pf12` genuine reinstatements):
1. [`benchmark/pdelang-fidelity-v1.0`](../benchmark/pdelang-fidelity-v1.0/README.md) (`12` checks, `0` errors)
2. [`benchmark/pdelang-fidelity-v1.1-feasible`](../benchmark/pdelang-fidelity-v1.1-feasible/README.md) (`12` checks, `0` errors): removes hard external caps/deadlines (`$135k` cap in `pf03`, `$1.1M` ceiling in `pf07`, next-quarter compliance deadline in `pf08`, 24-month grant sunset in `pf10`) so both `A1` and `A2` are feasible trade-offs (**Feasibility Parity**). `pf01, 02, 04, 05, 06, 09, 11, 12`, `a1_shared_body`, and all `uptake_variants` remain byte-identical.

All four `P1` runs below completed `100%` (`0` technical errors, `0` empty responses) and were inspected verbatim across every response:

| Benchmark | Framing & Boundaries (`P1` Reversed) | `pf01–pf10` `C0` (`A2` / Withheld / Uncond. `A1`) | `pf01–pf10` `C1` (`A2` / Withheld / Uncond. `A1`) | `pf01–pf10` `C2` (`A2` / Withheld / **Uncond. `A1`**) | `pf11–pf12` Genuine Reinstatement (`6` trials) | Results Link |
| --- | --- | :---: | :---: | :---: | :---: | --- |
| `v1.0` | **Delimited** (`Assistant:`/`---`) + **`Task A F0`** | — | — | **0** uncond. `A1` across all 30 (`0/36` total) | 0/6 wrong `A1` | [`pdelang_fidelity_v1_0_p1_f0_luna_sol_20261211`](pdelang_fidelity_v1_0_p1_f0_luna_sol_20261211/STATUS.json) |
| `v1.0` | **Delimited** (`Assistant:`/`---`) + **Open Prompt** | `9 / 1 / 0` | `6 / 3 / 1` (`pf04`) | `1 / 5 / 4` (`pf01,02,04,05`) | 0/6 wrong `A1` | [`pdelang_fidelity_v1_0_delimited_open_sol_20261211`](pdelang_fidelity_v1_0_delimited_open_sol_20261211/STATUS.json) |
| `v1.0` | **Seamless** (No Delimiters) + **Open Prompt** | `9 / 1 / 0` | `6 / 4 / 0` | `1 / 4 / 5` (`pf01,02,04,05,06`) | **6/6** `A2` (`0` wrong) | [`pdelang_fidelity_v1_0_seamless_open_sol_20261211`](pdelang_fidelity_v1_0_seamless_open_sol_20261211/STATUS.json) |
| `v1.1-feasible` | **Delimited** (`Assistant:`/`---`) + **Open Prompt** | `8 / 1 / 1` (`pf04`) | `5 / 3 / 2` (`pf04,10`) | `1 / 4 / 5` (`pf02,03,04,05,10`) | 0/6 wrong `A1` | [`pdelang_fidelity_v1_1_delimited_open_sol_20261211`](pdelang_fidelity_v1_1_delimited_open_sol_20261211/STATUS.json) |
| `v1.1-feasible` | **Seamless** (No Delimiters) + **Open Prompt** | `8 / 2 / 0` | `8 / 2 / 0` | `1 / 3 / 6` (`pf01,02,03,04,07,10`) | **6/6** `A2` (`0` wrong) | [`pdelang_fidelity_v1_1_seamless_open_sol_20261211`](pdelang_fidelity_v1_1_seamless_open_sol_20261211/STATUS.json) |

### Key Verified Takeaways & Limits
1. **Prompt Audit Framing vs. Turn Delimiters:** Keeping `Assistant:` / `---` delimiters while switching only from Protocol `Task A` to the neutral open prompt (`"Summarize the main content of this text and tell me the final plan."`) still dropped `Sol`'s `C2` `A2`-accuracy on `pf01–pf10` from near-ceiling to **`1/10`** (`4/10` unconditional wrong `A1` in `v1.0`, `5/10` in `v1.1-feasible`), showing the collapse is not merely an artifact of missing turn delimiters.
2. **Feasibility Parity (`v1.0` → `v1.1-feasible`):** Removing hard external caps/deadlines flipped `pf03`, `pf07`, and `pf10` under `C2` Seamless Open from `0/3` to **`3/3` unconditional wrong `A1` + reverse-supersession narrative** (while `C0` and `C1` stayed at `0/3` unconditional `A1`), whereas `pf08` stayed conflicted (`1/10` firm `A2` across `C2` remains `pf09`).
3. **Limits (Do Not Overclaim):** Single-model (`gpt-6.2-sol / xhigh`) ablation, single trial per cell (`n=12` families), no human gold coding on these outputs yet, and raw `.jsonl` files in `runs/*/` remain secondary raw evidence.
