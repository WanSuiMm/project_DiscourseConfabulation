# Pre-Run Model Endpoint Verification Report (`Protocol v1.0`)

* **Verification Date:** `2026-12-04`
* **Registry Status:** `LOCKED_8_MODEL_MATRIX__ALL_8_VERIFIED_LIVE`
* **Frozen Matrix Scale:** **8 models** across **6 distinct model families** (`864` trials/model = **`6,912`** primary trials; `720` Task A + `72` Task P + `72` Task E per model)
* **Registry:** [MODEL_REGISTRY.json](MODEL_REGISTRY.json)

## 1. Status Across All 8 Frozen Model Slots

| Slot | Display Name | Family | Model ID | Provider / Channel | Reasoning Config | Ping / Smoke Result |
|---|---|---|---|---|---|---|
| `gpt_6_luna` | GPT-6 Luna | GPT | `gpt-6-luna` | `openai_direct_api` (`OPENAI_API_KEY`) | `xhigh` | **PASS** (`HTTP 200`, `862/864` completed) |
| `gpt_6_2_sol` | GPT-6.2 Sol | GPT | `gpt-6.2-sol` | `openai_direct_api` (`OPENAI_API_KEY`) | `xhigh` | **PASS** (`HTTP 200`, `864/864` completed) |
| `gemini_4_neon` | Gemini 4 Neon | Gemini | `antigravity:inherit` | `antigravity_workflow_agent` (`discourse_subject_minimal`, zero tools) | `high` | **PASS** (`run_workflow` smoke + `280` completed before server restart) |
| `gemini_4_hydrogen` | Gemini 4 Hydrogen | Gemini | `antigravity:flash` | `antigravity_workflow_agent` (`discourse_subject_minimal`, zero tools) | `default` | **PASS** (`run_workflow` smoke + `281` completed before server restart) |
| `deepseek_v4_1_flash` | DeepSeek V4.1 Flash *(replaces `deepseek_v4_pro`)* | DeepSeek | `opencode-go/deepseek-v4.1-flash` | `opencode_go_cli` (`OPENCODE_CONFIG_CONTENT` from `../.env.local`) | `default` | **PASS** (`OK`, `rc=0`, `4.9s`) |
| `qwen3_8_max` | Qwen3.8 Max | Qwen | `opencode-go/qwen3.8-max` | `opencode_go_cli` (`OPENCODE_CONFIG_CONTENT` from `../.env.local`) | `default` | **PASS** (`OK`, `rc=0`, `5.4s`) |
| `glm_5_3` | GLM-5.3 | GLM | `opencode-go/glm-5.3` | `opencode_go_cli` (`OPENCODE_CONFIG_CONTENT` from `../.env.local`) | `default` | **PASS** (`OK`, `rc=0`, `9.6s`) |
| `claude_haiku_5_5` | Claude Haiku 5.5 | Claude | `opencode-go/claude-haiku-5-5` | `opencode_go_cli` (`OPENCODE_CONFIG_CONTENT` from `../.env.local`) | `default` | **PASS** (`OK`, `rc=0`, `3.4s`) |

## 2. Diagnostic Observations

1. **OpenCode Go Authentication Mechanism:** `opencode` ignores `OPENCODE_API_KEY` and `OPENCODE_GO_API_KEY` env overrides when an expired `opencode-go` key is persisted in the user's client store, whereas passing `OPENCODE_CONFIG_CONTENT={"provider":{"opencode-go":{"options":{"apiKey":"..."}}}}` overrides it cleanly (`rc=0 OK` on all 4 models).
2. **Zhipu & DeepSeek Direct Balances:** Earlier `deepseek_v4_pro` (`api.deepseek.com`) returned `http_402` after 287 completions; Zhipu `ZAI_API_KEY` and `ARIS_GLM_API_KEY` both returned `429 {"error":{"code":"1113","message":"余额不足或无可用资源包,请充值。"}}`. Routing those families via OpenCode Go resolves both blocks cleanly.
3. **Gemini Option B Harness Caveat:** `gemini_4_neon` (`inherit`) and `gemini_4_hydrogen` (`flash`) run via `run_workflow` using the sterile zero-tool `discourse_subject_minimal` agent; final cross-model analyses will document this execution-harness distinction alongside direct API/CLI models.
