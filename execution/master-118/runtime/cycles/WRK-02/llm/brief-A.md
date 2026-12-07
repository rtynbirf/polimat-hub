Implement the file `execution/master-118/runtime/llm_agent.py` for repository rtynbirf/polimat-hub (master issue #118 worker cycle).

Context: the repository has a lease-based task dispatcher (`execution/master-118/runtime/dispatcher.py`) and a GitHub Actions worker workflow that previously used the GitHub Copilot CLI as the coding executor. That dependency is being removed: the executor must now be an OpenAI-compatible chat-completions API client ("account LLM"). Your file is the executor core. It runs both inside GitHub Actions (key from env) and on a local machine.

Hard requirements:

1. Python 3.10+, standard library ONLY (argparse, json, os, re, shlex, subprocess, sys, time, hashlib, pathlib, urllib.request, urllib.error). No third-party imports.
2. Module must be importable with zero side effects (no network, no subprocess at import time). CLI under `if __name__ == "__main__": raise SystemExit(main())`.
3. Public surface (exact names):
   - `PROTECTED_PATTERNS`: tuple of regex pattern strings for protected paths: anything under `.github/workflows/`, any `CODEOWNERS` file, anything matching `branch-protection`, anything matching `security-policy`.
   - `diff_protected(diff_text)` -> list of protected path strings hit in the diff (parse `+++`/`---`/`diff --git` headers). Empty list means safe.
   - `extract_diff(text)` -> str. Returns the FIRST fenced ```diff block if present (without the fence); otherwise, if the text itself looks like a unified diff (contains a line starting with `--- ` and a line starting with `+++ `), return the text stripped; otherwise raise ValueError("no unified diff found").
   - `http_chat(base_url, model, api_key, messages, timeout=120)` -> parsed JSON dict. POST to `{base_url.rstrip('/')}/chat/completions` with headers `Authorization: Bearer <api_key>`, `Content-Type: application/json`, body `{"model": model, "messages": messages, "temperature": 0}` using urllib.request. On non-2xx raise RuntimeError with status code (never include api_key in the error).
   - module-level attribute `transport = http_chat` (tests monkeypatch it).
   - `chat_with_retries(messages, cfg, attempts=3)` -> content string (choices[0].message.content). Retry on RuntimeError with status 429 or 5xx, and on any non-HTTP transport exception, with backoff 2, 4, 8 seconds (use time.sleep). Re-raise after the last attempt. `cfg` is a dict with keys base_url, model, api_key.
   - `EXECUTOR_SYSTEM`: the system prompt string. It must instruct the model to: implement ONLY the bounded task in the provided brief; respond with EXACTLY ONE fenced ```diff block containing a unified patch against the current working tree; never touch `.github/workflows/`, CODEOWNERS, branch protection or security policy files; never include credentials or secrets; keep changes minimal; do not push or commit.
   - `run_rounds(task_brief, cfg, out_dir, rounds=3, test_cmd=None)` -> result dict. Loop:
     round 1 user message = task_brief;
     round N>1 user message = "Previous diff failed.\n\nTEST OUTPUT:\n<last test output or apply error>\n\nProduce a corrected full unified diff for the same bounded task."
     For each round: call chat_with_retries, extract_diff, reject if diff_protected non-empty (stop with protected-hit), validate with `git apply --check --binary --whitespace=nowarn` (cwd=repo root, subprocess list argv, never shell=True), apply with `git apply --binary --whitespace=nowarn`, run the test command via shlex.split, capture output.
     If tests pass (returncode 0) -> stop with ok=True.
     Per round artifacts written into out_dir: `round-N-request.json` (model, base_url, messages; NEVER api_key), `round-N-response.json` (full response JSON plus "content_sha256"), `round-N.diff`, `round-N-apply.log`, `round-N-test.log`.
   - `main(argv=None)`: argparse with `--task-file` (required), `--out-dir` (required), `--rounds` (int, default 3), `--model` (default env LLM_MODEL), `--base-url` (default env LLM_BASE_URL), `--api-key-env` (default "LLM_API_KEY"), `--test-cmd` (default "python3 -m unittest discover -s execution/master-118/runtime -p test_*.py -q"). Reads api key from os.environ[cfg api-key-env]; if missing -> exit 6 with a clear stderr message (never echo any env values). Writes `<out_dir>/state.json` with: ok, rounds_used, model, base_url, test_cmd, patch_sha256 (sha256 of the applied diff text bytes) or null, and error string or null.
   - Exit codes: 0 success (patch applied and tests green); 2 no usable diff extracted in the final round; 3 tests still failing after all rounds; 4 protected path hit; 5 transport failure after retries; 6 api key missing.
4. Never use shell=True; never interpolate model output into shell strings; never log or persist api_key.
5. Keep the whole file within ~220 lines, readable, with docstrings.

Respond with EXACTLY ONE fenced ```python block containing the complete file content.
