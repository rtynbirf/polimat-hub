#!/usr/bin/env python3
"""OpenAI-compatible account-LLM executor for polimat-hub worker cycles (stdlib only)."""
import argparse, hashlib, json, os, pathlib, re, shlex, subprocess, sys, time
import urllib.error, urllib.request

PROTECTED_PATTERNS = (r"\.github/workflows/", r"CODEOWNERS", r"branch-protection", r"security-policy")


def diff_protected(diff_text):
    """Return the sorted, duplicate-free list of protected paths hit by the diff."""
    protected_paths = set()
    for line in diff_text.split('\n'):
        if line.startswith('+++ ') or line.startswith('--- '):
            path = line[4:]
            if path == '/dev/null':
                continue
            path = re.sub(r'^[ab]/', '', path)
            protected_paths.add(path)
        elif line.startswith('diff --git '):
            parts = line.split(' ')
            if len(parts) >= 4:
                path = parts[3]
                path = re.sub(r'^b/', '', path)
                protected_paths.add(path)
    
    result = []
    for path in protected_paths:
        for pattern in PROTECTED_PATTERNS:
            if re.search(pattern, path):
                result.append(path)
                break
    return sorted(set(result))


def extract_diff(text):
    """First fenced ```diff block; else the raw unified diff stripped; else ValueError."""
    m = re.search(r"```diff\n(.*?)\n```", text, re.DOTALL)
    if m:
        return m.group(1).rstrip("\n")
    
    has_diff_start = any(line.startswith('--- ') for line in text.split('\n'))
    has_diff_end = any(line.startswith('+++ ') for line in text.split('\n'))
    
    if has_diff_start and has_diff_end:
        return text.strip()
    
    raise ValueError("no unified diff found")


def http_chat(base_url, model, api_key, messages, timeout=120):
    """POST one OpenAI-compatible chat completion; returns the parsed JSON dict."""
    url = base_url.rstrip("/") + "/chat/completions"
    body = json.dumps({"model": model, "messages": messages, "temperature": 0}).encode()
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    req = urllib.request.Request(url, data=body, headers=headers, method="POST")
    
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode())
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"HTTP {e.code}") from e
    except urllib.error.URLError as e:
        raise RuntimeError(f"URL error: {e.reason}") from e


transport = http_chat


def chat_with_retries(messages, cfg, attempts=3):
    """Return choices[0].message.content; retry EVERY exception with min(2**attempt, 8) backoff."""
    last = None
    for attempt in range(attempts):
        try:
            return transport(cfg["base_url"], cfg["model"], cfg["api_key"], messages, timeout=120)["choices"][0]["message"]["content"]
        except Exception as e:
            last = e
            time.sleep(min(2 ** attempt, 8))
    raise last


EXECUTOR_SYSTEM = ("You are an expert software developer implementing the bounded task described below. "
                  "Your response should be EXACTLY ONE fenced ```diff block containing a unified patch "
                  "against the current working tree. Never touch .github/workflows/, CODEOWNERS, "
                  "branch-protection or security-policy files. Never include credentials or secrets. "
                  "Keep changes minimal. Do not push or commit. No text outside the diff block.")


def run_rounds(task_brief, cfg, out_dir, rounds=3, test_cmd=None):
    """Run up to `rounds` LLM rounds; apply diffs; run tests; write per-round artifacts + state.json."""
    out_dir = pathlib.Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    state = {"ok": False, "rounds_used": 0, "model": cfg["model"], "base_url": cfg["base_url"],
             "test_cmd": test_cmd, "patch_sha256": None, "error": None}
    previous_diff = None
    last_failure = ""
    
    try:
        for round_num in range(1, rounds + 1):
            state["rounds_used"] = round_num
            
            # Build messages
            if round_num == 1:
                messages = [
                    {"role": "system", "content": EXECUTOR_SYSTEM},
                    {"role": "user", "content": task_brief}
                ]
            else:
                messages = [
                    {"role": "system", "content": EXECUTOR_SYSTEM},
                    {"role": "user", "content": task_brief},
                    {"role": "user", "content": 
                     f"Previous diff failed.\n\nFAILURE OUTPUT:\n{last_failure}\n\n"
                     "Produce a corrected full unified diff for the same bounded task."}
                ]
            
            # Write request
            request_data = {
                "model": cfg["model"],
                "base_url": cfg["base_url"],
                "messages": messages
            }
            with open(out_dir / f"round-{round_num}-request.json", "w") as f:
                json.dump(request_data, f, indent=2)
            
            # Get response
            content = chat_with_retries(messages, cfg)
            
            # Write response
            response_data = {
                "content": content,
                "content_sha256": hashlib.sha256(content.encode()).hexdigest()
            }
            with open(out_dir / f"round-{round_num}-response.json", "w") as f:
                json.dump(response_data, f, indent=2)
            
            # Extract diff
            try:
                diff = extract_diff(content)
            except ValueError as e:
                last_failure = str(e)
                continue
            
            # Check protected paths
            protected = diff_protected(diff)
            if protected:
                state["error"] = "Protected paths hit: " + ", ".join(protected)
                return finish(state, out_dir)
            
            # Normalize: LLM diffs often miss the trailing newline; git apply needs it
            if not diff.endswith("\n"):
                diff += "\n"
            
            # Write diff
            with open(out_dir / f"round-{round_num}.diff", "w") as f:
                f.write(diff)
            
            # Apply diff
            rc1 = subprocess.run(
                ["git", "apply", "--check", "--binary", "--whitespace=nowarn"],
                input=diff.encode(),
                capture_output=True
            )
            
            if rc1.returncode != 0:
                last_failure = rc1.stderr.decode(errors="replace")
                with open(out_dir / f"round-{round_num}-apply.log", "w") as f:
                    f.write(rc1.stderr.decode(errors="replace"))
                continue
            
            rc2 = subprocess.run(
                ["git", "apply", "--binary", "--whitespace=nowarn"],
                input=diff.encode(),
                capture_output=True
            )
            
            if rc2.returncode != 0:
                last_failure = rc2.stderr.decode(errors="replace")
                with open(out_dir / f"round-{round_num}-apply.log", "w") as f:
                    f.write(rc2.stderr.decode(errors="replace"))
                continue
            
            # Write apply log
            with open(out_dir / f"round-{round_num}-apply.log", "w") as f:
                f.write("applied")
            
            # Run tests
            if test_cmd:
                test_proc = subprocess.run(
                    shlex.split(test_cmd),
                    capture_output=True,
                    text=True
                )
                
                # Write test log
                with open(out_dir / f"round-{round_num}-test.log", "w") as f:
                    f.write(test_proc.stdout + test_proc.stderr)
                
                if test_proc.returncode == 0:
                    state["ok"] = True
                    state["patch_sha256"] = hashlib.sha256(diff.encode()).hexdigest()
                    break
                
                last_failure = test_proc.stdout + test_proc.stderr
                previous_diff = diff
    except Exception as e:
        state["error"] = "Transport error: " + str(e)
    finally:
        with open(out_dir / "state.json", "w") as f:
            json.dump(state, f, indent=2)
    
    return state


def finish(state, out_dir):
    """Helper to write state.json and return state."""
    with open(out_dir / "state.json", "w") as f:
        json.dump(state, f, indent=2)
    return state


def main(argv=None):
    """CLI: --task-file --out-dir [--rounds 3] [--model $LLM_MODEL] [--base-url $LLM_BASE_URL]
    [--api-key-env LLM_API_KEY] [--test-cmd 'python3 -m unittest discover -s execution/master-118/runtime -p test_*.py -q']"""
    parser = argparse.ArgumentParser()
    parser.add_argument("--task-file", required=True, help="Path to task brief file")
    parser.add_argument("--out-dir", required=True, help="Output directory for artifacts")
    parser.add_argument("--rounds", type=int, default=3, help="Maximum rounds to attempt")
    parser.add_argument("--model", default=os.environ.get("LLM_MODEL"), help="Model name")
    parser.add_argument("--base-url", default=os.environ.get("LLM_BASE_URL"), help="Base URL for API")
    parser.add_argument("--api-key-env", default="LLM_API_KEY", help="Environment variable for API key")
    parser.add_argument("--test-cmd", default="python3 -m unittest discover -s execution/master-118/runtime -p test_*.py -q",
                        help="Test command to run after each diff")
    
    args = parser.parse_args(argv)
    
    # Check required configuration
    if not args.model:
        print("Error: --model or LLM_MODEL environment variable required", file=sys.stderr)
        sys.exit(6)
    if not args.base_url:
        print("Error: --base-url or LLM_BASE_URL environment variable required", file=sys.stderr)
        sys.exit(6)
    
    # Get API key
    api_key_env = args.api_key_env
    api_key = os.environ.get(api_key_env)
    if not api_key:
        print(f"Error: {api_key_env} environment variable required", file=sys.stderr)
        sys.exit(6)
    
    # Read task brief
    with open(args.task_file, "r") as f:
        task_brief = f.read()
    
    # Prepare configuration
    cfg = {
        "model": args.model,
        "base_url": args.base_url,
        "api_key": api_key
    }
    
    # Run rounds
    state = run_rounds(task_brief, cfg, args.out_dir, args.rounds, args.test_cmd)
    
    # Exit with appropriate code
    if state.get("error"):
        error = state["error"]
        # FIX-WF 2027-01-01: провал вслух — причина в stderr лога рана, а не только в
        # state.json (раны 52837874982/52838735860 ушли с exit 5 молча: улика писалась
        # в .agent-evidence/llm/state.json и терялась вместе с пустым артефактом).
        print(f"llm_agent: executor failed: {error}", file=sys.stderr)
        print(f"llm_agent: детали раундов и state.json — в out-dir {args.out_dir}", file=sys.stderr)
        if "Protected paths hit" in error:
            sys.exit(4)
        elif "Transport error" in error:
            sys.exit(5)
        elif "no unified diff found" in error:
            sys.exit(2)
        else:
            sys.exit(3)
    elif state["ok"]:
        sys.exit(0)
    else:
        sys.exit(3)


if __name__ == "__main__":
    main()