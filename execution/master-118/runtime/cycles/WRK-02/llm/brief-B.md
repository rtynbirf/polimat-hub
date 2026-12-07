Implement the file `execution/master-118/runtime/test_llm_agent.py` — the unit test suite for `execution/master-118/runtime/llm_agent.py` (an OpenAI-compatible LLM executor for the polimat-hub worker cycle).

The tests run with: `python3 -m unittest discover -s execution/master-118/runtime -p test_*.py` from the repository root. Style must match the sibling `test_dispatcher.py` (stdlib unittest, hermetic, no network).

The contract of `llm_agent.py` that your tests must verify:

- `PROTECTED_PATTERNS`: tuple of regex strings for protected paths (`.github/workflows/`, `CODEOWNERS`, `branch-protection`, `security-policy`).
- `diff_protected(diff_text)` -> list of protected paths hit. It must catch protected paths written BOTH as `+++ b/<path>` AND as `--- a/<path>` (and `+++ <path>`/`--- <path>` without prefixes); `/dev/null` lines are ignored.
- `extract_diff(text)` -> str: first fenced ```diff block if present; otherwise the whole stripped text if it looks like a unified diff (has a line starting `--- ` and one starting `+++ `); otherwise raises ValueError.
- `http_chat(base_url, model, api_key, messages, timeout=120)` -> parsed JSON dict; POST `{base_url.rstrip('/')}/chat/completions` with `Authorization: Bearer <api_key>`; raises RuntimeError on transport/HTTP failure (must not leak the api key in messages).
- module attribute `transport` is the injectable transport callable (signature `transport(base_url, model, api_key, messages, timeout=120)`).
- `chat_with_retries(messages, cfg, attempts=3)` -> the CONTENT STRING `choices[0].message.content`. It retries on RuntimeError whose message contains "HTTP 429" or starts with "HTTP 5", and on any other transport exception, with short backoff (must not sleep long in tests — patch or tolerate; design the retries so tests can pass attempts=3 and fake failures; it is acceptable that backoff is `min(2 ** attempt, 8)` seconds — your tests must monkeypatch `llm_agent.time.sleep` to a no-op to stay fast).
- `run_rounds(task_brief, cfg, out_dir, rounds=3, test_cmd=None)` -> result dict with keys ok, rounds_used, model, base_url, test_cmd, patch_sha256, error. Behavior:
  - round 1 user message = task_brief; round N>1 messages include the previous diff and the previous test/apply failure output;
  - writes per-round artifacts into out_dir: round-N-request.json, round-N-response.json, round-N.diff, round-N-apply.log, round-N-test.log and final state.json;
  - refuses protected paths (state error contains "Protected paths hit") BEFORE applying;
  - validates with `git apply --check` then applies with `git apply` in the CURRENT WORKING DIRECTORY (subprocess list argv, never shell=True);
  - runs test_cmd via shlex.split; test pass (returncode 0) -> ok=True and stops; failure -> next round with failure output;
  - patch_sha256 = sha256 hex digest of the applied diff text bytes (utf-8).
- Never logs or persists the api key anywhere in out_dir artifacts.

Required tests (all hermetic; create temp git repos with subprocess `git init`, `git -C ... config user.email/user.name`, an initial commit; for run_rounds tests os.chdir into the temp repo in setUp/tearDown and restore the original cwd):

1. test_extract_diff_fenced_block_returns_body
2. test_extract_diff_raw_unified_diff_returned_stripped
3. test_extract_diff_garbage_raises_value_error
4. test_diff_protected_catches_a_prefix_and_devnull_ignored (protected via `+++ b/.github/workflows/x.yml`, `--- a/CODEOWNERS`, `+++ branch-protection/rules.json`; clean path `execution/master-118/runtime/x.py` returns [])
5. test_chat_with_retries_retries_on_5xx_then_succeeds (fake transport raises RuntimeError("HTTP 503") once then returns a valid response dict; monkeypatch time.sleep; assert result is the content string and transport was called twice)
6. test_chat_with_retries_retries_on_transport_exception_then_raises_after_attempts (fake transport always raises RuntimeError("URL error: no route"); assert RuntimeError propagates after 3 attempts, sleep monkeypatched)
7. test_run_rounds_happy_path_two_test_rounds: temp repo with initial commit; fake transport returns round 1 a fenced diff creating `hello.txt` with content `v1`, round 2 a diff changing it to `v2`; test_cmd = `python3 -c "import sys; sys.exit(0 if open('hello.txt').read().strip()=='v2' else 1)"`; assert ok True, rounds_used == 2, state.json exists, round-1-test.log exists, patch_sha256 is a 64-hex digest, and NO artifact file contains the fake api key string `test-key-123`.
8. test_run_rounds_apply_failure_is_fed_back: fake transport round 1 returns a diff that CANNOT apply (patch against a non-existent file), round 2 returns a valid diff creating `fixed.txt`; test_cmd `true`; assert ok True, rounds_used == 2, and round-2-request.json messages contain the string "Previous diff failed" (apply failure was fed back).
9. test_run_rounds_refuses_protected_paths_before_apply: fake transport returns a diff touching `.github/workflows/inject.yml`; assert ok False, error contains "Protected paths hit", and the working tree does NOT contain `.github/workflows/inject.yml` (git status --porcelain empty).

Also required:
- no third-party imports; stdlib only (unittest, json, os, re, subprocess, sys, tempfile, pathlib are enough);
- each fake transport must record call arguments so tests can assert base_url/model/api_key/messages were passed;
- keep under ~200 lines.

Respond with EXACTLY ONE fenced ```python block containing the complete file content.
