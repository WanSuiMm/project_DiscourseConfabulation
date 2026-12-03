# Pre-Run Model Endpoint Verification Report (`Protocol v1.0`)

* **Verification Date:** `2026-12-03`
* **Registry Status:** `LOCKED_8_MODEL_MATRIX__4_VERIFIED_LIVE`
* **Frozen Matrix Scale:** **8 models** across **6 distinct model families** (`864` trials/model = **`6,912`** primary trials; `720` Task A + `72` Task P + `72` Task E per model)
* **Registry:** [MODEL_REGISTRY.json](MODEL_REGISTRY.json)

## 1. Status Across All 8 Frozen Model Slots

| Slot | Display Name | Family | Model ID | Provider / Channel | Reasoning Config | Ping Result | Wave |
|---|---|---|---|---|---|---|---|
| `gpt_6_luna` | GPT-6 Luna | GPT | `gpt-6-luna` | `openai_direct_api` (`OPENAI_API_KEY` from gitignored `../.env.local`, 24h key) | `xhigh` | **PASS** (`HTTP 200`, `OK`) | **Wave 1 (864)** |
| `gpt_6_2_sol` | GPT-6.2 Sol | GPT | `gpt-6.2-sol` | `openai_direct_api` (`OPENAI_API_KEY` from gitignored `../.env.local`, 24h key) | `xhigh` | **PASS** (`HTTP 200`, `OK`) | **Wave 1 (864)** |
| `deepseek_v4_pro` | DeepSeek V4 Pro | DeepSeek | `deepseek-v4-pro` | `deepseek_direct_api` (`DEEPSEEK_API_KEY`) | `default` | **PASS** (`HTTP 200`, `OK`) | **Wave 1 (864)** |
| `glm_5_3` | GLM-5.3 | GLM | `glm-5.3` | `zhipu_direct_api` (`ZAI_API_KEY`) | `default` | **PASS** (`HTTP 200`, `OK`) | **Wave 1 (864)** |
| `claude_haiku_5_5` | Claude Haiku 5.5 | Claude | `opencode-go/claude-haiku-5-5` | `opencode_go_cli` | `default` | **FAIL** (`rc=1`, `OPENCODE_GO_API_KEY` in `../.env.local` identical to expired host key) | Wave 2 (864) |
| `qwen3_8_max` | Qwen3.8 Max | Qwen | `opencode-go/qwen3.8-max` | `opencode_go_cli` | `default` | **FAIL** (`rc=1`, `OPENCODE_GO_API_KEY` expired) | Wave 2 (864) |
| `gemini_4_neon` | Gemini 4 Neon | Gemini | `""` *(withheld until verified)* | `antigravity_standalone_tbd` | `high` | **PENDING** (`agy` CLI & `google-antigravity` SDK not installed on host) | Wave 2 (864) |
| `gemini_4_hydrogen` | Gemini 4 Hydrogen | Gemini | `""` *(withheld until verified)* | `antigravity_standalone_tbd` | `default` | **PENDING** (`agy` CLI & `google-antigravity` SDK not installed on host) | Wave 2 (864) |

## 2. Notes & Caveats

1. **Wave 1 Direct HTTPS Endpoints (3,456 trials):** `gpt-6-luna` and `gpt-6.2-sol` passed HTTP 200 `"OK"` checks against `https://api.openai.com/v1/chat/completions` (`reasoning_effort="xhigh"`, since Chat Completions rejects `"max"` and documents `"xhigh"` as highest tier for both models). `deepseek-v4-pro` and `glm-5.3` passed HTTP 200 `"OK"` checks via official direct endpoints.
2. **OpenCode Go Models (`claude-haiku-5-5`, `qwen3.8-max`):** `../.env.local` `OPENCODE_GO_API_KEY` was verified identical to the existing environment variable and returns `rc=1` (`Error: This API key has expired` on `opencode-go/claude-haiku-5-5`). Needs a newly generated OpenCode Go API key plus quota/ToS confirmation.
3. **Standalone Gemini Interfaces (`gemini_4_neon`, `gemini_4_hydrogen`):** Neither `agy`/`antigravity`/`gemini` CLI binaries nor the `google-antigravity` Python package (`ModuleNotFoundError`) are installed on this host, and no `GEMINI_API_KEY` is configured. `model_id` stays empty (`""`) until a standalone non-orchestrator interface or API key is installed and verified.
4. **Compute/Reasoning Caveat:** Differing reasoning tiers (`xhigh` / `high` / `default`) across slots do not equate compute budgets and must not be interpreted alone as causal evidence of model-scale or reasoning-budget effects.
