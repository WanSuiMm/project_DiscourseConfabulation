# Frozen Primary Model List (`Protocol v1.0`)

* **Status:** `FROZEN (8 Models / 6 Independent Families / 6,912 Primary Requests — ALL 8 VERIFIED LIVE)`
* **Machine-Readable Registry:** [MODEL_REGISTRY.json](MODEL_REGISTRY.json)
* **Endpoint Verification Log:** [ENDPOINT_VERIFICATION_REPORT.md](ENDPOINT_VERIFICATION_REPORT.md)
* **Frozen 6,912-Trial Manifest:** [RUN_PLAN_FULL_60.jsonl](../../benchmark/confirmatory-v1.0/splits/RUN_PLAN_FULL_60.jsonl)

---

## 1. Frozen 8-Model / 6-Family Matrix

| `slot_id` | Display Name | Family | Reasoning Config | Planned Channel | Exact `model_id` | Execution Backend / Route | Current Verification Status | Scale |
|---|---|---|---|---|---|---|---|---:|
| `gpt_6_luna` | GPT-6 Luna | GPT | `xhigh` | OpenAI Direct API (`../.env.local` 24h key) | `gpt-6-luna` | `openai_direct_api` | `VERIFIED_CONNECTIVITY_PING` | 864 |
| `gpt_6_2_sol` | GPT-6.2 Sol | GPT | `xhigh` | OpenAI Direct API (`../.env.local` 24h key) | `gpt-6.2-sol` | `openai_direct_api` | `VERIFIED_CONNECTIVITY_PING` | 864 |
| `gemini_4_neon` | Gemini 4 Neon | Gemini | `high` | Antigravity `run_workflow` (Option B; zero tools) | `antigravity:inherit` | `antigravity_workflow_agent` (`discourse_subject_minimal`) | `VERIFIED_CONNECTIVITY_PING` | 864 |
| `gemini_4_hydrogen` | Gemini 4 Hydrogen | Gemini | `default` | Antigravity `run_workflow` (Option B; zero tools) | `antigravity:flash` | `antigravity_workflow_agent` (`discourse_subject_minimal`) | `VERIFIED_CONNECTIVITY_PING` | 864 |
| `deepseek_v4_1_flash` | DeepSeek V4.1 Flash *(replaces `deepseek_v4_pro`)* | DeepSeek | `default` | OpenCode Go (`../.env.local` `OPENCODE_GO_API_KEY`) | `opencode-go/deepseek-v4.1-flash` | `opencode_go_cli` (`OPENCODE_CONFIG_CONTENT`) | `VERIFIED_CONNECTIVITY_PING` | 864 |
| `qwen3_8_max` | Qwen3.8 Max | Qwen | `default` | OpenCode Go (`../.env.local` `OPENCODE_GO_API_KEY`) | `opencode-go/qwen3.8-max` | `opencode_go_cli` (`OPENCODE_CONFIG_CONTENT`) | `VERIFIED_CONNECTIVITY_PING` | 864 |
| `glm_5_3` | GLM-5.3 | GLM | `default` | OpenCode Go (`../.env.local` `OPENCODE_GO_API_KEY`) | `opencode-go/glm-5.3` | `opencode_go_cli` (`OPENCODE_CONFIG_CONTENT`) | `VERIFIED_CONNECTIVITY_PING` | 864 |
| `claude_haiku_5_5` | Claude Haiku 5.5 | Claude | `default` | OpenCode Go (`../.env.local` `OPENCODE_GO_API_KEY`) | `opencode-go/claude-haiku-5-5` | `opencode_go_cli` (`OPENCODE_CONFIG_CONTENT`) | `VERIFIED_CONNECTIVITY_PING` | 864 |

---

## 2. Primary Experimental Scale (Excluding Judge Calls)

| Task | Scope | Per Model | 8-Model Total |
|---|---|---:|---:|
| **Task A** (`task_a`) | 60 families × 3 conditions (`C0/C1/C2`) × 2 orders (`P0/P1`) × 2 frames (`F0/F1`) | 720 | 5,760 |
| **Task P** (`task_p`) | 24 frozen P/E families × 3 conditions × `P1` × `F1` | 72 | 576 |
| **Task E** (`task_e`) | 24 frozen P/E families × 3 conditions × `P1` × `F1` | 72 | 576 |
| **Total Primary Requests** | — | **864** | **6,912** |

---

## 3. Pre-Run Constraints & Methodological Caveats

1. **Non-equivalent compute budgets:** Differing reasoning settings (`xhigh` / `high` / `default`) across models reflect configured interface settings rather than equalized compute budgets; within-family tier pairs must not be used alone as causal proof of model-scale or reasoning-compute effects.
2. **Gemini Option B agent-harness note:** `gemini_4_neon` and `gemini_4_hydrogen` run under Antigravity `run_workflow` with `discourse_subject_minimal` (no workspace/MCP/subagent tools, sterile prompt `F + O + Task`). Results must note this agent-harness execution mode alongside single-turn API/CLI models.
3. **Channel & Quota History:** `deepseek_v4_pro` was stopped after `http_402` balance exhaustion and replaced by `deepseek_v4_1_flash` on OpenCode Go; Zhipu direct `ZAI_API_KEY` & `ARIS_GLM_API_KEY` both returned `429 code 1113 (余额不足)`, so `glm_5_3` moved to `opencode-go/glm-5.3` using the renewed `OPENCODE_GO_API_KEY` passed cleanly via `OPENCODE_CONFIG_CONTENT`.
