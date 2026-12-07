STRICT STDLIB CORRECTION for `execution/master-118/runtime/llm_agent.py`. Your version does `import openai` and calls `openai.ChatCompletion.create` / `openai.OpenAI(...)` — THIRD-PARTY. The runtime environment has no `openai` package and the contract forbids third-party imports.

Replace ALL openai usage with the stdlib urllib transport exactly as specified:

```python
def http_chat(base_url, model, api_key, messages, timeout=120):
    """POST one OpenAI-compatible chat completion; returns parsed JSON."""
    url = base_url.rstrip("/") + "/chat/completions"
    body = json.dumps({"model": model, "messages": messages, "temperature": 0}).encode()
    req = urllib.request.Request(url, data=body, headers={
        "Authorization": "Bearer " + api_key,
        "Content-Type": "application/json",
    })
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode())
```

plus `transport = http_chat` right after it, and `chat_with_retries` calling the module-level `transport(...)`. Allowed imports ONLY: argparse, json, os, re, shlex, subprocess, sys, time, hashlib, pathlib, urllib.request, urllib.error.

Everything else stays: the 4 PROTECTED_PATTERNS, diff_protected (a//b/ prefix strip, /dev/null ignored), extract_diff, chat_with_retries returning the content string with retry-on-every-exception (backoff min(2**attempt, 8)), run_rounds with git apply --check + apply, marker "Previous diff failed", per-round artifacts, state.json on every path, patch_sha256 only on success, exit codes 0/2/3/4/5/6, compact style (<= 210 lines).

Respond with EXACTLY ONE fenced ```python block containing the complete file and NOTHING after it.
