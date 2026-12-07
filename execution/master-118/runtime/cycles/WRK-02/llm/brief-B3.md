CRITICAL SCOPE CORRECTION. Your test file `test_llm_agent.py` invented functions that DO NOT EXIST and are NOT part of the contract: create_branch, commit_changes, push_changes, create_issue, create_pull_request, review_pull_request, update_issue, update_pull_request, generate_diff. All of those tests ERROR with ImportError.

The contract of `llm_agent.py` contains ONLY these names, and your tests may reference ONLY these:
- PROTECTED_PATTERNS (tuple of regex strings)
- diff_protected(diff_text) -> list of protected paths
- extract_diff(text) -> str (first fenced ```diff block; else raw unified diff; else ValueError)
- http_chat(base_url, model, api_key, messages, timeout=120) -> dict
- module attribute `transport` (injectable callable)
- chat_with_retries(messages, cfg, attempts=3) -> content STRING choices[0].message.content, retries on HTTP 429/5xx and transport exceptions with short backoff
- run_rounds(task_brief, cfg, out_dir, rounds=3, test_cmd=None) -> dict with ok, rounds_used, model, base_url, test_cmd, patch_sha256, error
- EXECUTOR_SYSTEM (string)

Rewrite the file as EXACTLY these 9 test methods, nothing more, nothing less:
1. test_extract_diff_fenced_block_returns_body
2. test_extract_diff_raw_unified_diff_returned_stripped
3. test_extract_diff_garbage_raises_value_error
4. test_diff_protected_catches_a_prefix_and_devnull_ignored
5. test_chat_with_retries_retries_on_5xx_then_succeeds (monkeypatch llm_agent.time.sleep with a no-op; fake transport raises RuntimeError("HTTP 503") once then returns {"choices":[{"message":{"content":"hi"}}]} twice-assert)
6. test_chat_with_retries_retries_on_transport_exception_then_raises_after_attempts (fake transport always raises RuntimeError("URL error: no route"); assert RuntimeError after 3 attempts)
7. test_run_rounds_happy_path_two_test_rounds (temp git repo; round 1 fenced diff creates hello.txt = v1, round 2 diff changes it to v2; test_cmd python3 -c "import sys; sys.exit(0 if open('hello.txt').read().strip()=='v2' else 1)"; assert ok True, rounds_used == 2, state.json and round-1-test.log exist, patch_sha256 is 64-hex, no artifact contains "test-key-123")
8. test_run_rounds_apply_failure_is_fed_back (round 1 diff against a non-existent file cannot apply, round 2 creates fixed.txt; test_cmd true; assert ok True, rounds_used == 2, round-2-request.json messages contain "Previous diff failed")
9. test_run_rounds_refuses_protected_paths_before_apply (diff touches .github/workflows/inject.yml; assert ok False, error contains "Protected paths hit", git status --porcelain is empty)

Rules: stdlib unittest only (unittest, json, os, subprocess, tempfile, shutil, hashlib are enough; NO unittest.mock needed — patch by direct attribute assignment inside try/finally); for run_rounds tests os.chdir into a temp git repo (git init, config user.email/user.name, initial commit) in setUp, restore original cwd and remove temp dirs in tearDown; monkeypatch llm_agent.transport and llm_agent.time.sleep by assignment and restore in finally.

Respond with EXACTLY ONE fenced ```python block containing the complete corrected file content.
