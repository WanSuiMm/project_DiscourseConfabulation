# Pre-Run Model Endpoint Verification Report (`Protocol v1.0`)

* **Verification Date:** `2026-12-03`
* **Scope:** Minimal 1-word connectivity pings only (`"Reply with exactly: OK"`, with closed stdin); **0** benchmark trials executed.
* **Registry Updated:** [MODEL_REGISTRY.json](MODEL_REGISTRY.json)

## 1. Connectivity Ping Results

| Slot / Candidate | Invocation Route | Model ID Reported | Exit Code | Latency | Outcome |
|---|---|---|---:|---:|---|
| `gpt_primary` (live) | `codex` CLI (`0.171.0`, `exec --sandbox read-only --ephemeral`) | `gpt-6.2-sol` (`provider: openai`, `reasoning effort: max`) | `0` | `13.9s` | **PASS** (`OK`; `7,654` tokens reported by CLI) |
| `open_weight_primary` (live) | `opencode run --pure -m deepseek/deepseek-v4-pro` | `deepseek/deepseek-v4-pro` (`DEEPSEEK_API_KEY`) | `0` | `7.4s` | **PASS** (`OK`) |
| `opencode` secondary check | `opencode run --pure -m opencode/deepseek-v4.1-flash-free` | `opencode/deepseek-v4.1-flash-free` | `0` | `7.7s` | **PASS** (`OK`) |
| `opencode-go` GPT candidate | `opencode run --pure -m opencode-go/gpt-5.6-luna` | `opencode-go/gpt-5.6-luna` | `1` | `6.3s` | **FAIL** (`OPENCODE_GO_API_KEY` expired) |
| `opencode-go` Qwen candidate | `opencode run --pure -m opencode-go/qwen3.8-max` | `opencode-go/qwen3.8-max` | `1` | `5.1s` | **FAIL** (`OPENCODE_GO_API_KEY` expired) |
| `opencode-go` DeepSeek candidate | `opencode run --pure -m opencode-go/deepseek-v4-pro` | `opencode-go/deepseek-v4-pro` | `1` | `5.2s` | **FAIL** (`OPENCODE_GO_API_KEY` expired) |
| `opencode-go` Grok candidate | `opencode run --pure -m opencode-go/grok-4.7` | `opencode-go/grok-4.7` | `1` | `6.9s` | **FAIL** (`OPENCODE_GO_API_KEY` expired) |
| `gemini_primary` | Standalone Gemini CLI / `GEMINI_API_KEY` / `opencode models` | — | — | — | **MISSING_STANDALONE_ENDPOINT** (no Gemini CLI, API key env var, or Gemini model in `opencode models`) |

## 2. Operational Notes Observed During Pings

1. **Closed stdin requirement (`stdin=DEVNULL`):** Both `codex exec` and `opencode run` must be invoked with closed/empty stdin (`stdin=subprocess.DEVNULL`) in automated non-interactive runners; leaving stdin open causes `codex exec` (`Reading additional input from stdin...`) or `opencode run` to block waiting for EOF.
2. **Provider separation:** `deepseek/deepseek-v4-pro` (`DEEPSEEK_API_KEY`) is live and independent of `opencode-go/*`, whereas all tested `opencode-go/*` models (`gpt-5.6-luna`, `qwen3.8-max`, `deepseek-v4-pro`, `grok-4.7`) currently fail with `"This API key has expired"`.

## 3. Open Pre-Run Decision Required Before Launching the 2,592-Request Run

* **Slot 1 (`gpt_primary`):** Verified (`codex` CLI `gpt-6.2-sol`, `reasoning effort: max`).
* **Slot 3 (`open_weight_primary`):** Verified (`deepseek/deepseek-v4-pro`).
* **Slot 2 (`gemini_primary`):** **Needs owner confirmation** before locking the 3-model registry and dispatching 2,592 trials:
  - **Option A (Keep Gemini family):** Supply a `GEMINI_API_KEY` or configured Gemini endpoint/model ID to populate Slot 2.
  - **Option B (Renew `opencode-go` for Qwen/Grok or swap to another family):** Renew `OPENCODE_GO_API_KEY` (to unlock e.g. `opencode-go/qwen3.8-max` or `opencode-go/grok-4.7` alongside `deepseek/deepseek-v4-pro`) or configure another third-family endpoint (e.g., GLM/MiMo via `ZAI_API_KEY` / `MIMO_API_KEY`).
