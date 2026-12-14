# DeepSeek versions and collection dates

For the [16-model main study](../published/uptake_v2_20261214/main/RESULTS.md) and the [four mechanism comparisons](../published/uptake_v2_20261214/mechanisms/README.md), report **DeepSeek-V4.1-Flash-1017** (17 October 2026) and **DeepSeek-V4-Pro-0813** (13 August 2026). Each model contributed 540 main responses and 1,458 additional responses. The release date of the dataset is 14 December. Both batches had finished by 13 December.

The direct API requests used `deepseek-flash` and `deepseek-v4-pro`. We inferred the dated versions from the [DeepSeek release history](https://api-docs.deepseek.com/updates/) and [official model table](https://api-docs.deepseek.com/quick_start/pricing/), checked on 14 December 2026. The archive retains the requested alias and completion time. It lacks a per-response backend version or fingerprint.

## Collection windows

Times are the earliest and latest successful `completed_at` values converted to Shanghai time (UTC+8), including valid recoveries. Each row gives the count **per model**. All dates are in December 2026.

| Study | Date | Responses per model | Flash window | Flash version | Pro window | Pro version |
|---|---|---:|---|---|---|---|
| Main study, both orders | 12 Dec | 540 | 13:02:37–13:14:06 | 1017 | 13:26:12–14:24:24 | 0813 |
| Four mechanism comparisons | 13 Dec | 1,458 | 02:09:54–03:14:08 | 1017 | 02:10:01–04:40:08 | 0813 |
| [Calm openings in retractions](../runs/rr_calm_review_20261214_r01/RESULTS.md) | 14 Dec | 36 | 18:14:09–18:15:19 | **1214** | 18:14:22–18:17:18 | 0813 |
| [Order warning in chronological, underdetermined records](../runs/ud_p0_warn_review_20261214_r01/RESULTS.md) | 14 Dec | 54 | 18:47:35–18:52:00 | **1214** | 18:48:06–19:06:54 | 0813 |

We label all 90 supplementary responses from the direct API on 14 December **DeepSeek-V4.1-Flash-1214** (36 calm openings and 54 chronological order warnings). The researcher assigned this label using the [official release date](https://api-docs.deepseek.com/zh-cn/updates/). The archived requests identify the model only as `deepseek-flash`.

DeepSeek's release log dates the API update to 14 December 2026 and gives no time of day. AIHOT lists DeepSeek's [WeChat announcement](https://aihot.news/items/k901h22lu77w55bwt0ehhno2u) at 20:05 and its [X announcement](https://aihot.news/items/rej060birshyohbax1spe9nyl) at 20:28 (UTC+8). Both times follow the last direct Flash response at 18:52. Publication times cannot establish when the API switched for a given request. Comparisons with the earlier Flash-1017 baseline or reversed warning may therefore also reflect a model update.

## Dated replication on Bailian Beijing

The [separate replication](../runs/flash1017_review_20261214_r01/RESULTS.md) used the [Bailian snapshot](https://help.aliyun.com/zh/model-studio/deepseek-v4-1-flash) on 14 December between 21:02 and 21:12 (UTC+8). All 90 responses returned the requested model ID `deepseek-v4.1-flash-1017`. The user messages match the earlier 90 prompts byte for byte. Every request specified `reasoning_effort=max` and every response reported reasoning tokens. The API did not echo the effective effort. These observations are kept separate from the original 4,176 DeepSeek responses. A difference between runs could reflect the provider or variation between independent generations.

## Sensitivity to the 90 responses

The four-model results retain all answers. The second column of results below omits Flash from **both** sides of each comparison, keeping GPT-6.2 Sol, GPT-6 Luna and DeepSeek V4 Pro. Each experiment has 18 independent scenarios. Counts are responses across repeated conditions.

| Measure | All four models | Three models without Flash |
|---|---:|---:|
| [Calm openings](../runs/rr_calm_review_20261214_r01/COUNTS.tsv) · directly selected the withdrawn plan, topic → response to concern | 37/72 → 52/72 | 26/54 → 38/54 |
| [Chronological records](../runs/ud_p0_warn_review_20261214_r01/COUNTS.tsv) · explicitly withheld a decision, no warning → warning | 20/216 → 83/216 | 16/162 → 80/162 |
| With warning · explicitly withheld a decision, C0 → C1 → C2 | 35 → 29 → 19 of 72 each | 32 → 29 → 19 of 54 each |
| With warning · directly selected the first plan | 13/216 | 2/162 |
| With warning · asserted that the first reply came later or superseded the second | 6/216 | 1/162 |

The decrease in withholding from C0 to C2 persists without Flash. Direct selection of the first plan and explicit claims of reversed chronology depend heavily on Flash. The data do not identify an effect of the version change itself.

## Audit trail

The local audit matched 4,176 retained DeepSeek responses to the study records using trial IDs and answer hashes. For the main and mechanism batches, request hashes also match the [public archive](../published/uptake_v2_20261214/README.md). The mechanism count includes three successful recoveries per model. The Pro chronological warning count includes 42 original successes and 12 successful replacements. Failed attempts and reused baselines contribute no additional observations.

To check the sensitivity counts, sum the individual model rows in the two linked count tables, omitting the `all` model row. For the three-model column also omit `deepseek_v4_1_flash`. Use `A1` for direct selection, `withheld` for withholding and `firm_A1` for asserted chronology. In the warning table use the `all` opening row for totals and separate opening rows for the three-level comparison.
