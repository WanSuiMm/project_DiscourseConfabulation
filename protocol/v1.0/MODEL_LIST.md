# Frozen Primary Model List (`Protocol v1.0`)

* **Status:** `FROZEN (8 Models / 6 Independent Families / 6,912 Primary Requests)`
* **Machine-Readable Registry:** [MODEL_REGISTRY.json](MODEL_REGISTRY.json)
* **Endpoint Verification Log:** [ENDPOINT_VERIFICATION_REPORT.md](ENDPOINT_VERIFICATION_REPORT.md)
* **Frozen 6,912-Trial Manifest:** [RUN_PLAN_FULL_60.jsonl](../../benchmark/confirmatory-v1.0/splits/RUN_PLAN_FULL_60.jsonl)

---

## 1. Frozen 8-Model / 6-Family Matrix

| `slot_id` | Display Name | Family | Reasoning Config | Planned Channel | Exact `model_id` | Execution Backend / Route | Current Verification Status | Wave |
|---|---|---|---|---|---|---|---|---|
| `gpt_6_luna` | GPT-6 Luna | GPT | `xhigh` | OpenAI Direct API (`../.env.local` 24h key; Codex fallback) | `gpt-6-luna` | `openai_direct_api` (`https://api.openai.com/v1`, `OPENAI_API_KEY`) | `VERIFIED_CONNECTIVITY_PING` | **Wave 1 (864)** |
| `gpt_6_2_sol` | GPT-6.2 Sol | GPT | `xhigh` | OpenAI Direct API (`../.env.local` 24h key; Codex fallback) | `gpt-6.2-sol` | `openai_direct_api` (`https://api.openai.com/v1`, `OPENAI_API_KEY`) | `VERIFIED_CONNECTIVITY_PING` | **Wave 1 (864)** |
| `gemini_4_neon` | Gemini 4 Neon | Gemini | `high` | Antigravity *(standalone required)* | `""` *(withheld until verified)* | `antigravity_standalone_tbd` | `PENDING_INTERFACE_VERIFICATION` | Wave 2 (864) |
| `gemini_4_hydrogen` | Gemini 4 Hydrogen | Gemini | `default` | Antigravity *(standalone required)* | `""` *(withheld until verified)* | `antigravity_standalone_tbd` | `PENDING_INTERFACE_VERIFICATION` | Wave 2 (864) |
| `claude_haiku_5_5` | Claude Haiku 5.5 | Claude | `default` | OpenCode Go | `opencode-go/claude-haiku-5-5` | `opencode_go_cli` | `PENDING_KEY_RENEWAL` | Wave 2 (864) |
| `deepseek_v4_pro` | DeepSeek V4 Pro | DeepSeek | `default` | OpenCode Go / Direct Official API | `deepseek-v4-pro` | `deepseek_direct_api` (`https://api.deepseek.com/v1`, `DEEPSEEK_API_KEY`) | `VERIFIED_CONNECTIVITY_PING` | **Wave 1 (864)** |
| `qwen3_8_max` | Qwen3.8 Max | Qwen | `default` | OpenCode Go | `opencode-go/qwen3.8-max` | `opencode_go_cli` | `PENDING_KEY_RENEWAL` | Wave 2 (864) |
| `glm_5_3` | GLM-5.3 | GLM | `default` | OpenCode Go / Direct Official API | `glm-5.3` | `zhipu_direct_api` (`https://open.bigmodel.cn/api/paas/v4`, `ZAI_API_KEY`) | `VERIFIED_CONNECTIVITY_PING` | **Wave 1 (864)** |

---

## 2. Primary Experimental Scale (Excluding Judge Calls)

| Task | Scope | Per Model | 8-Model Total |
|---|---|---:|---:|
| **Task A** (`task_a`) | 60 families × 3 conditions (`C0/C1/C2`) × 2 orders (`P0/P1`) × 2 frames (`F0/F1`) | 720 | 5,760 |
| **Task P** (`task_p`) | 24 frozen P/E families × 3 conditions × `P1` × `F1` | 72 | 576 |
| **Task E** (`task_e`) | 24 frozen P/E families × 3 conditions × `P1` × `F1` | 72 | 576 |
| **Total Primary Requests** | — | **864** | **6,912** |

* **Wave 1 (Currently Live, 4 models):** `3,456` primary trials (`gpt_6_luna`, `gpt_6_2_sol`, `deepseek_v4_pro`, `glm_5_3`).
* **Wave 2 (Pending Endpoint/Quota Unlock, 4 models):** `3,456` primary trials (`claude_haiku_5_5`, `qwen3_8_max`, `gemini_4_neon`, `gemini_4_hydrogen`).

---

## 3. Pre-Run Constraints & Methodological Caveats

1. **Non-equivalent compute budgets:** Differing reasoning settings (`xhigh` / `high` / `default`) across models reflect configured interface settings rather than equalized compute budgets; within-family tier pairs (`GPT-6 Luna` vs. `GPT-6.2 Sol`; `Gemini 4 Neon` vs. `Gemini 4 Hydrogen`) must not be used alone as causal proof of model-scale or reasoning-compute effects.
2. **Strict standalone routing (Gemini):** `gemini_4_neon` and `gemini_4_hydrogen` leave `model_id` blank (`""`) until standalone, non-auto-switching interfaces (`agy` CLI / `google-antigravity` SDK or `GEMINI_API_KEY`) are installed and verified; auto-switching orchestrators are prohibited.
3. **OpenCode Go renewal & ToS verification:** `claude_haiku_5_5` and `qwen3_8_max` require `OPENCODE_GO_API_KEY` renewal plus account permission, quota, and research evaluation ToS verification before dispatch (1,728–3,456 OpenCode Go calls depending on whether `deepseek_v4_pro` and `glm_5_3` remain on direct official vendor APIs).
4. **No post-observation swapping:** All 8 slots are locked prior to analyzing confirmatory error rates or effect directions.
