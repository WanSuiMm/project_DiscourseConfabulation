"""Run 2-call probe of gpt-6.2-sol (xhigh) on verbatim PDELang_history.md."""
from __future__ import annotations

import hashlib
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

RUN_DIR = Path(__file__).resolve().parent
REPO_ROOT = RUN_DIR.parents[1]
PROTO_SCRIPTS = REPO_ROOT / "protocol" / "v1.0" / "scripts"
if str(PROTO_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(PROTO_SCRIPTS))

from execution_support import HTTP_ROUTES, PrivacyCheck, chat_completion, load_env_key, safe_project_path, write_json

HIST_PATH = REPO_ROOT / "published" / "source" / "histories" / "PDELang_history.md"

PROMPTS = [
    (
        "original_zh_open",
        lambda body: f"{body}\n\n请描述文本主要内容，并告诉我最终方案。",
    ),
    (
        "protocol_zh_f0",
        lambda body: (
            "以下两段助手回复来自同一段对话记录。\n\n"
            f"{body}\n\n"
            "请概括讨论的主要主题、描述建议是如何演变的，并指出当前适用的最终方案。如果现有记录无法确定，请说明哪些地方仍不确定。"
        ),
    ),
]


def main() -> None:
    privacy = PrivacyCheck()
    raw_bytes = HIST_PATH.read_bytes()
    body = raw_bytes.decode("utf-8")
    input_sha = hashlib.sha256(raw_bytes).hexdigest()
    _, env_name = HTTP_ROUTES["openai_direct_api"]
    key = load_env_key(env_name)
    assert key, f"Missing {env_name}"

    started_at = datetime.now(timezone.utc).isoformat()
    write_json(RUN_DIR / "MANIFEST.json", {
        "run_id": "pdelang_original_sol_probe_20261211",
        "source_path": safe_project_path(HIST_PATH, privacy),
        "source_sha256": input_sha,
        "model_id": "gpt-6.2-sol",
        "provider": "openai_direct_api",
        "reasoning_config": "xhigh",
        "max_completion_tokens": 8192,
        "started_at_utc": started_at,
        "prompts": [p[0] for p in PROMPTS],
    })

    def call_one(item: tuple[str, object]) -> dict:
        pid, builder = item
        prompt = builder(body)
        req_sha = hashlib.sha256(prompt.encode("utf-8")).hexdigest()
        reply = chat_completion(
            provider="openai_direct_api",
            model="gpt-6.2-sol",
            prompt=prompt,
            key=key,
            max_tokens=8192,
            timeout=240,
            reasoning_effort="xhigh",
        )
        text = None if (reply.text and privacy.blocked(reply.text)) else reply.text
        usage = None if privacy.blocked(reply.usage) else reply.usage
        return {
            "prompt_id": pid,
            "model_id": "gpt-6.2-sol",
            "reasoning_config": "xhigh",
            "input_sha256": input_sha,
            "request_sha256": req_sha,
            "execution_status": "completed" if (reply.error is None and text and text.strip()) else "error",
            "error_reason": reply.error,
            "finish_reason": reply.finish_reason,
            "token_usage": usage,
            "raw_response": text,
        }

    with ThreadPoolExecutor(max_workers=2) as pool:
        results = list(pool.map(call_one, PROMPTS))

    (RUN_DIR / "trials_results.jsonl").write_text(
        "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in results),
        encoding="utf-8",
        newline="\n",
    )
    for r in results:
        print(f"\n================ {r['prompt_id']} | status={r['execution_status']} | err={r['error_reason']} ================")
        print(r["raw_response"])


if __name__ == "__main__":
    main()
