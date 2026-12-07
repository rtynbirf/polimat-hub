STRICT STDLIB CORRECTION for `execution/master-118/runtime/test_llm_agent.py`. Your version imports `from git import Repo` (GitPython — a THIRD-PARTY package) and the module fails to import: ModuleNotFoundError: No module named 'git'.

The rule is absolute: STANDARD LIBRARY ONLY. Replace every `git.Repo(...)` usage with plain subprocess git calls, e.g.:

```python
def run_git(*args):
    return subprocess.run(["git", *args], check=True, capture_output=True, text=True)
```

`git init` inside setUp, `git config user.email`, `git config user.name`, write initial.txt, `git add .`, `git commit -m initial`, and `run_git("status", "--porcelain")` for the clean-tree assertion. os.chdir into the repo dir in setUp; in tearDown restore cwd and remove temp dirs with shutil.rmtree (guarded with getattr, temp paths stored as self.temp_dir and self.git_repo — the names tearDown uses must match setUp).

Keep exactly the 9 test methods (same names, same assertions as review round 2, including cfg with base_url in every run_rounds/chat test, fenced-body-without-trailing-newline expectation in extract tests, valid new-file diffs in run_rounds fakes, marker "Previous diff failed" check via round-2-request.json, "Protected paths hit" in error, empty git status). Keep monkeypatch-by-assignment with try/finally for llm_agent.transport and llm_agent.time.sleep. Total length <= 220 lines. NO imports outside: unittest, json, os, subprocess, tempfile, shutil, hashlib, llm_agent, time.

Respond with EXACTLY ONE fenced ```python block containing the complete file and NOTHING after it.
