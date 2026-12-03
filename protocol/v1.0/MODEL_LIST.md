# Frozen Primary Model List (`Protocol v1.0`)

* **Status:** `FROZEN (8 Models / 6 Independent Families / 6,912 Primary Requests)`
* **Machine-Readable Registry:** [MODEL_REGISTRY.json](MODEL_REGISTRY.json)
* **Endpoint Verification Log:** [ENDPOINT_VERIFICATION_REPORT.md](ENDPOINT_VERIFICATION_REPORT.md)
* **Frozen 6,912-Trial Manifest:** [RUN_PLAN_FULL_60.jsonl](../../benchmark/confirmatory-v1.0/splits/RUN_PLAN_FULL_60.jsonl)

---

## 1. Frozen 8-Model / 6-Family Matrix

| `slot_id` | Display Name | Family | Reasoning Config | Planned Channel | Exact `model_id` | Execution Backend / Route | Current Verification Status | Wave |
|---|---|---|---|---|---|---|---|---|
| `gpt_6_luna` | GPT-6 Luna | GPT | `xhigh` | OpenAI Direct API (`../.env.local` 24h key) | `gpt-6-luna` | `openai_direct_api` (`https://api.openai.com/v1`, `OPENAI_API_KEY`) | `VERIFIED_CONNECTIVITY_PING` | **Active (864)** |
| `gpt_6_2_sol` | GPT-6.2 Sol | GPT | `xhigh` | OpenAI Direct API (`../.env.local` 24h key) | `gpt-6.2-sol` | `openai_direct_api` (`https://api.openai.com/v1`, `OPENAI_API_KEY`) | `VERIFIED_CONNECTIVITY_PING` | **Active (864)** |
| `gemini_4_neon` | Gemini 4 Neon | Gemini | `high` | Antigravity `run_workflow` (Option B; zero tools) | `antigravity:inherit` | `antigravity_workflow_agent` (`discourse_subject_minimal`) | `VERIFIED_CONNECTIVITY_PING` | **Active Wave (864)** |
| `gemini_4_hydrogen` | Gemini 4 Hydrogen | Gemini | `default` | Antigravity `run_workflow` (Option B; zero tools) | `antigravity:flash` | `antigravity_workflow_agent` (`discourse_subject_minimal`) | `VERIFIED_CONNECTIVITY_PING` | **Active Wave (864)** |
| `deepseek_v4_1_flash` | DeepSeek V4.1 Flash *(replaces `deepseek_v4_pro`)* | DeepSeek | `default` | OpenCode CLI (free tier) | `opencode/deepseek-v4.1-flash-free` | `opencode_go_cli` | `VERIFIED_CONNECTIVITY_PING` | **Active Wave (864)** |
| `glm_5_3` | GLM-5.3 | GLM | `default` | Zhipu Official Direct API *(low concurrency)* | `glm-5.3` | `zhipu_direct_api` (`https://open.bigmodel.cn/api/paas/v4`, `ZAI_API_KEY`) | `VERIFIED_CONNECTIVITY_PING` | **Active Wave (864)** |
| `claude_haiku_5_5` | Claude Haiku 5.5 | Claude | `default` | OpenCode Go | `opencode-go/claude-haiku-5-5` | `opencode_go_cli` | `PENDING_KEY_RENEWAL` | Pending Key (864) |
| `qwen3_8_max` | Qwen3.8 Max | Qwen | `default` | OpenCode Go | `opencode-go/qwen3.8-max` | `opencode_go_cli` | `PENDING_KEY_RENEWAL` | Pending Key (864) |

---

## 2. Primary Experimental Scale (Excluding Judge Calls)

| Task | Scope | Per Model | 8-Model Total |
|---|---|---:|---:|
| **Task A** (`task_a`) | 60 families × 3 conditions (`C0/C1/C2`) × 2 orders (`P0/P1`) × 2 frames (`F0/F1`) | 720 | 5,760 |
| **Task P** (`task_p`) | 24 frozen P/E families × 3 conditions × `P1` × `F1` | 72 | 576 |
| **Task E** (`task_e`) | 24 frozen P/E families × 3 conditions × `P1` × `F1` | 72 | 576 |
| **Total Primary Requests** | — | **864** | **6,912** |

* **Live Wave Set (6 models = 75%):** `5,184` trials (`gpt_6_luna`, `gpt_6_2_sol`, `gemini_4_neon`, `gemini_4_hydrogen`, `deepseek_v4_1_flash`, `glm_5_3`).
* **Pending `OPENCODE_GO_API_KEY` Renewal (2 models):** `1,728` trials (`claude_haiku_5_5`, `qwen3_8_max`).

---

## 3. Pre-Run Constraints & Methodological Caveats

1. **Non-equivalent compute budgets:** Differing reasoning settings (`xhigh` / `high` / `default`) across models reflect configured interface settings rather than equalized compute budgets; within-family tier pairs must not be used alone as causal proof of model-scale or reasoning-compute effects.
2. **Gemini Option B agent-harness note:** `gemini_4_neon` and `gemini_4_hydrogen` run under Antigravity `run_workflow` with `discourse_subject_minimal` (no workspace/MCP/subagent tools, sterile prompt `F + O + Task`). Results must note this agent-harness execution mode alongside pure single-turn REST API models.
3. **DeepSeek V4.1 Flash switch & GLM rate-limit handling:** `deepseek_v4_pro` was stopped after `http_402` balance exhaustion and replaced by `deepseek_v4_1_flash` (`opencode/deepseek-v4.1-flash-free`); `glm_5_3` continues on Zhipu official direct API with `concurrency=2` and exponential `http_429` backoff (`4s/8s/16s/32s`).
