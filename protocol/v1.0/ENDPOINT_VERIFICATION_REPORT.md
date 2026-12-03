# Pre-Run Model Endpoint Verification Report (`Protocol v1.0`)

* **Verification Date:** `2026-12-03`
* **Registry Status:** `LOCKED_8_MODEL_MATRIX__6_VERIFIED_LIVE`
* **Frozen Matrix Scale:** **8 models** across **6 distinct model families** (`864` trials/model = **`6,912`** primary trials; `720` Task A + `72` Task P + `72` Task E per model)
* **Registry:** [MODEL_REGISTRY.json](MODEL_REGISTRY.json)

## 1. Status Across All 8 Frozen Model Slots

| Slot | Display Name | Family | Model ID | Provider / Channel | Reasoning Config | Smoke / Ping Result | Status |
|---|---|---|---|---|---|---|---|
| `gpt_6_luna` | GPT-6 Luna | GPT | `gpt-6-luna` | `openai_direct_api` (`OPENAI_API_KEY` from gitignored `../.env.local`) | `xhigh` | **PASS** (`HTTP 200`, 1-trial smoke `completed`, `889` chars) | **Live (864)** |
| `gpt_6_2_sol` | GPT-6.2 Sol | GPT | `gpt-6.2-sol` | `openai_direct_api` (`OPENAI_API_KEY` from gitignored `../.env.local`) | `xhigh` | **PASS** (`HTTP 200`, 1-trial smoke `completed`, `944` chars) | **Live (864)** |
| `gemini_4_neon` | Gemini 4 Neon | Gemini | `antigravity:inherit` | `antigravity_workflow_agent` (`discourse_subject_minimal`, zero tools) | `high` | **PASS** (`run_workflow` 1-trial smoke `completed`) | **Live (864)** |
| `gemini_4_hydrogen` | Gemini 4 Hydrogen | Gemini | `antigravity:flash` | `antigravity_workflow_agent` (`discourse_subject_minimal`, zero tools) | `default` | **PASS** (`run_workflow` 1-trial smoke `completed`) | **Live (864)** |
| `deepseek_v4_1_flash` | DeepSeek V4.1 Flash *(replaces `deepseek_v4_pro`)* | DeepSeek | `opencode/deepseek-v4.1-flash-free` | `opencode_go_cli` (free tier) | `default` | **PASS** (`OK`, 1-trial smoke `completed`, `900` chars) | **Live (864)** |
| `glm_5_3` | GLM-5.3 | GLM | `glm-5.3` | `zhipu_direct_api` (`ZAI_API_KEY`, low concurrency + `429` backoff) | `default` | **PASS** (`HTTP 200`, `OK`, `reasoning_tokens=11`) | **Live (864)** |
| `claude_haiku_5_5` | Claude Haiku 5.5 | Claude | `opencode-go/claude-haiku-5-5` | `opencode_go_cli` | `default` | **FAIL** (`rc=1`, `OPENCODE_GO_API_KEY` in `../.env.local` expired) | Pending Key (864) |
| `qwen3_8_max` | Qwen3.8 Max | Qwen | `opencode-go/qwen3.8-max` | `opencode_go_cli` | `default` | **FAIL** (`rc=1`, `OPENCODE_GO_API_KEY` expired) | Pending Key (864) |

## 2. Operational & Protocol Notes

1. **Active 6-Model Live Set (`5,184 / 6,912` trials = 75%):** `gpt_6_luna`, `gpt_6_2_sol`, `gemini_4_neon`, `gemini_4_hydrogen`, `deepseek_v4_1_flash`, and `glm_5_3` all passed live smoke/ping verification.
2. **DeepSeek Slot Substitution:** Earlier `deepseek_v4_pro` (`https://api.deepseek.com/v1`) stopped after 287 completions due to account balance limits (`http_402`) and was replaced pre-analysis per user instruction with `deepseek_v4_1_flash` (`opencode/deepseek-v4.1-flash-free`).
3. **GLM Official Direct API (`concurrency=2`):** Continues via `zhipu_direct_api` with increased `HTTP_MAX_ATTEMPTS = 5` and `4 * 2^(attempt-1)`s `http_429` backoff after earlier concurrency-12 throttling.
4. **Gemini Option B Harness Caveat:** `gemini_4_neon` (`inherit`) and `gemini_4_hydrogen` (`flash`) run via `run_workflow` using the sterile zero-tool `discourse_subject_minimal` agent; final cross-model analyses will document this execution-harness distinction alongside direct REST endpoints.
5. **Remaining OpenCode Go Slots (`1,728` trials):** `claude_haiku_5_5` and `qwen3_8_max` await a renewed `OPENCODE_GO_API_KEY`.
