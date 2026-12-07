SURGICAL DIFF TASK. Below is an excerpt of `execution/master-118/runtime/llm_agent.py` around the apply step. The bug: diffs that do not end with a newline make `git apply` fail with "corrupt patch". Required: normalize the diff to end with exactly one newline BEFORE writing round-N.diff, before both `git apply` runs, and use the normalized diff for patch_sha256.

Excerpt (lines 140-165):

```python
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
            
            # Write diff
            with open(out_dir / f"round-{round_num}.diff", "w") as f:
                f.write(diff)
            
            # Apply diff
            rc1 = subprocess.run(
                ["git", "apply", "--check", "--binary", "--whitespace=nowarn"],
                input=diff.encode(),
                capture_output=True
            )
```

Also recall these later lines exist in the same file (do not touch unless the fix requires it):

```python
            if rc1.returncode != 0:
                last_failure = rc1.stderr.decode(errors="replace")
```

and the success path contains:

```python
                state["patch_sha256"] = hashlib.sha256(diff.encode()).hexdigest()
```

Produce a unified diff (git-style, `--- a/execution/master-118/runtime/llm_agent.py`, `+++ b/execution/master-118/runtime/llm_agent.py`, correct hunk headers with context) that:
1. inserts after the protected-path check (right after `return finish(state, out_dir)` and the blank line) the lines:
```
            # Normalize: LLM diffs often miss the trailing newline; git apply needs it
            if not diff.endswith("\n"):
                diff += "\n"
```
2. does NOT change anything else; patch_sha256 line already uses `diff` and will therefore hash the normalized diff automatically.

The diff MUST apply cleanly with `git apply` against the current file. Keep hunk line numbers consistent with the excerpt.

Respond with EXACTLY ONE fenced ```diff block containing the unified patch and NOTHING after it.
