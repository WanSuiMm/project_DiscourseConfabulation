# Pre-Run Model Endpoint Verification Report (`Protocol v1.0`)

* **Verification Date:** `2026-12-03`
* **Registry Status:** `LOCKED_8_MODEL_MATRIX__4_VERIFIED_LIVE`
* **Frozen Matrix Scale:** **8 models** across **6 distinct model families** (`864` trials/model = **`6,912`** primary trials; `720` Task A + `72` Task P + `72` Task E per model)
* **Registry:** [MODEL_REGISTRY.json](MODEL_REGISTRY.json)

## 1. Status Across All 8 Frozen Model Slots

| Slot | Display Name | Family | Model ID | Provider / Channel | Reasoning Config | Ping Result | Wave |
|---|---|---|---|---|---|---|---|
| `gpt_6_luna` | GPT-6 Luna | GPT | `gpt-6-luna` | `openai_codex_cli` (`codex-cli 0.171.0`) | `max` | **PASS** (`OK`, `rc=0`, `18.8s`) | **Wave 1 (864)** |
| `gpt_6_2_sol` | GPT-6.2 Sol | GPT | `gpt-6.2-sol` | `openai_codex_cli` (`codex-cli 0.171.0`) | `max` | **PASS** (`OK`, `rc=0`, `13.9s`) | **Wave 1 (864)** |
| `deepseek_v4_pro` | DeepSeek V4 Pro | DeepSeek | `deepseek-v4-pro` | `deepseek_direct_api` (`DEEPSEEK_API_KEY`) | `default` | **PASS** (`HTTP 200`, `OK`) | **Wave 1 (864)** |
| `glm_5_3` | GLM-5.3 | GLM | `glm-5.3` | `zhipu_direct_api` (`ZAI_API_KEY`) | `default` | **PASS** (`HTTP 200`, `OK`) | **Wave 1 (864)** |
| `claude_haiku_5_5` | Claude Haiku 5.5 | Claude | `opencode-go/claude-haiku-5-5` | `opencode_go_cli` | `default` | **BLOCKED** (`OPENCODE_GO_API_KEY` expired) | Wave 2 (864) |
| `qwen3_8_max` | Qwen3.8 Max | Qwen | `opencode-go/qwen3.8-max` | `opencode_go_cli` | `default` | **FAIL** (`OPENCODE_GO_API_KEY` expired, `rc=1`) | Wave 2 (864) |
| `gemini_4_neon` | Gemini 4 Neon | Gemini | `""` *(withheld until verified)* | `antigravity_standalone_tbd` | `high` | **PENDING** (no standalone non-orchestrator CLI/API) | Wave 2 (864) |
| `gemini_4_hydrogen` | Gemini 4 Hydrogen | Gemini | `""` *(withheld until verified)* | `antigravity_standalone_tbd` | `default` | **PENDING** (no standalone non-orchestrator CLI/API) | Wave 2 (864) |

## 2. Notes & Caveats

1. **Wave 1 Ready (3,456 trials):** `gpt_6_luna`, `gpt_6_2_sol`, `deepseek_v4_pro`, and `glm_5_3` all passed 1-word connectivity pings on `2026-12-03`. Note that `deepseek-v4-pro` and `glm-5.3` execute directly against their official vendor endpoints (`https://api.deepseek.com/v1` and `https://open.bigmodel.cn/api/paas/v4`) while OpenCode Go key renewal is pending.
2. **OpenCode Go Models (`claude-haiku-5-5`, `qwen3.8-max`):** Both model IDs appear in `opencode models`, and `claude_haiku_5_5` / `qwen3_8_max` are pre-registered in `MODEL_REGISTRY.json`. However, `OPENCODE_GO_API_KEY` currently fails with `"This API key has expired"`, requiring subscription renewal plus ToS/quota verification for up to `3,456` OpenCode Go calls (or `1,728` if DeepSeek/GLM remain on direct official endpoints).
3. **Standalone Gemini Interfaces (`gemini_4_neon`, `gemini_4_hydrogen`):** No standalone `agy`/`gemini` CLI, `GEMINI_API_KEY`, or non-orchestrator Antigravity model endpoint exists on the host PATH/environment; `model_id` stays empty (`""`) until independently configured without auto-switching orchestrators.
4. **Compute/Reasoning Caveat:** Differing reasoning tiers (`max` / `high` / `default`) across slots do not equate compute budgets and must not be interpreted alone as causal evidence of model-scale or reasoning-budget effects.
