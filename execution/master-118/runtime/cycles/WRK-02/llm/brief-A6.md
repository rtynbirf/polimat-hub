FULL REWRITE of `execution/master-118/runtime/llm_agent.py` with a FIXED SKELETON. Your previous versions drifted signatures (diff_protected(a,b), chat_with_retries without attempts, run_rounds without test_cmd, PROTECTED_PATTERNS as list, extract_diff returning '' and not raising). Those signatures broke the unit tests. The signatures below are FINAL and match the tests exactly. Emit the file following the skeleton EXACTLY: same function names, same signatures, same order, same CLI; implement the bodies per the numbered requirements. Allowed imports ONLY: argparse, json, os, re, shlex, subprocess, sys, time, hashlib, pathlib, urllib.request, urllib.error.

SKELETON (implement bodies; do not change signatures):

```python
#!/usr/bin/env python3
"""OpenAI-compatible account-LLM executor for polimat-hub worker cycles (stdlib only)."""
import argparse, hashlib, json, os, pathlib, re, shlex, subprocess, sys, time
import urllib.error, urllib.request

PROTECTED_PATTERNS = (r"\.github/workflows/", r"CODEOWNERS", r"branch-protection", r"security-policy")


def diff_protected(diff_text):
    """Return the sorted, duplicate-free list of protected paths hit by the diff."""
    # 1. For every line starting with '+++ ', '--- ' or 'diff --git ':
    #    - '+++ PATH' / '--- PATH': take PATH, strip a leading 'a/' or 'b/', skip '/dev/null'
    #    - 'diff --git a/X b/Y': take the Y part, strip leading 'b/'
    # 2. A path is protected when re.search(pattern, path) matches any pattern in PROTECTED_PATTERNS.
    # 3. Return sorted(set(protected)).


def extract_diff(text):
    """First fenced ```diff block; else the raw unified diff stripped; else ValueError."""
    # 1. m = re.search(r"```diff\n(.*?)\n```", text, re.DOTALL) -> return m.group(1).rstrip("\n") if m
    # 2. Else, if any line starts with '--- ' AND any line starts with '+++ ' -> return text.strip()
    # 3. Else raise ValueError("no unified diff found")


def http_chat(base_url, model, api_key, messages, timeout=120):
    """POST one OpenAI-compatible chat completion; returns the parsed JSON dict."""
    # url = base_url.rstrip("/") + "/chat/completions"
    # body = json.dumps({"model": model, "messages": messages, "temperature": 0}).encode()
    # headers: Authorization "Bearer " + api_key, Content-Type application/json
    # urllib.request.urlopen(...); with-block; json.loads(resp.read().decode())
    # On HTTPError/URLError raise RuntimeError("HTTP <code>") / RuntimeError("URL error: <reason>") — never include api_key.


transport = http_chat


def chat_with_retries(messages, cfg, attempts=3):
    """Return choices[0].message.content; retry EVERY exception with min(2**attempt, 8) backoff."""
    # last = None
    # for attempt in range(attempts):
    #     try: return transport(cfg["base_url"], cfg["model"], cfg["api_key"], messages, timeout=120)["choices"][0]["message"]["content"]
    #     except Exception as e: last = e; time.sleep(min(2 ** attempt, 8))
    # raise last


EXECUTOR_SYSTEM = (...)
# 8 lines max: implement ONLY the bounded task in the brief; answer with EXACTLY ONE fenced ```diff block
# containing a unified patch against the current working tree; never touch .github/workflows/, CODEOWNERS,
# branch-protection or security-policy files; never include credentials or secrets; keep changes minimal;
# do not push or commit; no text outside the diff block.


def run_rounds(task_brief, cfg, out_dir, rounds=3, test_cmd=None):
    """Run up to `rounds` LLM rounds; apply diffs; run tests; write per-round artifacts + state.json."""
    # out_dir = pathlib.Path(out_dir); out_dir.mkdir(parents=True, exist_ok=True)
    # state = {"ok": False, "rounds_used": 0, "model": cfg["model"], "base_url": cfg["base_url"],
    #          "test_cmd": test_cmd, "patch_sha256": None, "error": None}
    # previous_diff = None; last_failure = ""
    # try:
    #     for round_num in range(1, rounds + 1):
    #         state["rounds_used"] = round_num
    #         build messages:
    #           round 1: [{"role": "system", "content": EXECUTOR_SYSTEM}, {"role": "user", "content": task_brief}]
    #           round N: system + user task_brief + {"role": "user", "content":
    #                     "Previous diff failed.\n\nFAILURE OUTPUT:\n" + last_failure +
    #                     "\n\nProduce a corrected full unified diff for the same bounded task."}
    #         write round-N-request.json {model, base_url, messages}  (NEVER api_key)
    #         content = chat_with_retries(messages, cfg)
    #         write round-N-response.json {"content": content, "content_sha256": sha256(content)}
    #         try: diff = extract_diff(content) except ValueError as e: last_failure = str(e); continue
    #         protected = diff_protected(diff)
    #         if protected: state["error"] = "Protected paths hit: " + ", ".join(protected); return finish(state, out_dir)
    #         write round-N.diff
    #         apply check then apply:
    #           rc1 = subprocess.run(["git", "apply", "--check", "--binary", "--whitespace=nowarn"],
    #                                input=diff.encode(), capture_output=True)   # cwd stays the process cwd (repo root)
    #           if rc1.returncode != 0: last_failure = rc1.stderr.decode(errors="replace"); write round-N-apply.log; continue
    #           rc2 = subprocess.run(["git", "apply", "--binary", "--whitespace=nowarn"],
    #                                input=diff.encode(), capture_output=True)
    #           if rc2.returncode != 0: last_failure = rc2.stderr.decode(errors="replace"); write round-N-apply.log; continue
    #         write round-N-apply.log with "applied"
    #         test run: subprocess.run(shlex.split(test_cmd), capture_output=True, text=True)
    #         write round-N-test.log with stdout+stderr
    #         if proc.returncode == 0:
    #             state["ok"] = True; state["patch_sha256"] = hashlib.sha256(diff.encode()).hexdigest(); break
    #         last_failure = test output; previous_diff = diff
    # except Exception as e:                       # transport or unexpected failure
    #     state["error"] = "Transport error: " + str(e)
    # finally:
    #     write state.json in out_dir with json.dump(state, indent=2)
    # return state


def main(argv=None):
    """CLI: --task-file --out-dir [--rounds 3] [--model $LLM_MODEL] [--base-url $LLM_BASE_URL]
    [--api-key-env LLM_API_KEY] [--test-cmd 'python3 -m unittest discover -s execution/master-118/runtime -p test_*.py -q']"""
    # parse args; model/base_url default from env; api key from os.environ[api_key_env]
    # missing/empty key -> stderr message naming the variable (no values echoed); return 6
    # state = run_rounds(task_brief, cfg, out_dir, rounds, test_cmd)
    # exit codes: 0 ok; 4 "Protected paths hit" in error; 5 "Transport error" in error; 2 no unified diff found in error; 3 otherwise
```

Also required: `state` json written on EVERY path (use the try/finally above); artifacts: round-N-request.json, round-N-response.json, round-N.diff, round-N-apply.log, round-N-test.log; no api_key in any artifact; <= 210 lines total.

Respond with EXACTLY ONE fenced ```python block containing the complete file and NOTHING after it.
