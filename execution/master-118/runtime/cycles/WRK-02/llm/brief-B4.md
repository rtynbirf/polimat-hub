REVIEW ROUND 2 for `execution/master-118/runtime/test_llm_agent.py`. Fix EXACTLY these defects; do not change the 9 test names or their assertions beyond what is listed:

FIX 1 (plumbing) — tearDown uses `self.temp_repo` which setUp never created (AttributeError on every test). tearDown must remove exactly what setUp created: `self.temp_dir` and `self.git_repo`, and restore the original cwd. Guard with getattr so a setUp failure does not mask as tearDown AttributeError.

FIX 2 — the two `chat_with_retries` tests pass cfg WITHOUT base_url: use `cfg={"base_url": "https://fake.local/v1", "model": "test-model", "api_key": "test-key-123"}` in both. Keep the monkeypatch-by-assignment style with try/finally restore (transport and time.sleep).

FIX 3 — `test_extract_diff_fenced_block_returns_body`: the contract says the fenced body WITHOUT trailing newline is returned. Your input's fenced body ends `+new` right before the closing fence, so the expected value must be `"--- a/file.txt\n+++ b/file.txt\n@@ -1 +1 @@\n-old\n+new"` (no trailing \n). Same for `test_extract_diff_raw_unified_diff_returned_stripped`: `extract_diff` strips, so expected value has no trailing newline.

FIX 4 — `test_run_rounds_happy_path_two_test_rounds`: your fake diffs modify `hello.txt` which does not exist in the repo, so `git apply` fails. Use new-file diffs: round 1 content `--- /dev/null\n+++ b/hello.txt\n@@ -0,0 +1 @@\n+v1`, round 2 content `--- a/hello.txt\n+++ b/hello.txt\n@@ -1 +1 @@\n-v1\n+v2` (both inside one ```diff fence in the fake response). The fake transport decides the round by checking whether the LAST message contains the marker "Previous diff failed": round 1 (marker absent) returns the v1 diff, round 2 (marker present) returns the v2 diff. Keep assertions: ok True, rounds_used == 2, state.json exists, round-1-test.log exists, patch_sha256 length 64, and no artifact under out_dir contains "test-key-123".

FIX 5 — `test_run_rounds_apply_failure_is_fed_back`: your round-1 diff targets `nonexistent.txt` (apply fails — good), round 2 must create `fixed.txt` as a new-file diff (`--- /dev/null`, `+++ b/fixed.txt`) — yours already does; keep it. Keep the assertion that round-2-request.json messages contain "Previous diff failed".

FIX 6 — `test_run_rounds_refuses_protected_paths_before_apply` and the happy-path test must pass `cfg` WITH base_url as in FIX 2. The protected-path test's diff header lines must use `+++ b/.github/workflows/inject.yml` with `--- /dev/null` so git would create the file only if the gate were bypassed; keep assertions: ok False, "Protected paths hit" in error, `git status --porcelain` output empty.

Do not invent any function or test outside the 9 names. Respond with EXACTLY ONE fenced ```python block containing the complete corrected `test_llm_agent.py`.
