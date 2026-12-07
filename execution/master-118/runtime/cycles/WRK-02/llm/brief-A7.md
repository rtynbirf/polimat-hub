ONE PRECISE FIX in `execution/master-118/runtime/llm_agent.py`. Two run_rounds tests fail with `error: corrupt patch at line N` because the extracted diff does not end with a newline (very common in LLM-produced diffs) and `git apply` rejects it.

Required change, in `run_rounds`, AFTER the protected-path check and BEFORE writing round-N.diff / running `git apply --check`:

```python
if not diff.endswith("\n"):
    diff += "\n"
```

Consequences to apply consistently:
- round-N.diff is written with the normalized diff;
- `git apply --check --binary --whitespace=nowarn` and `git apply --binary --whitespace=nowarn` receive the normalized diff on stdin;
- `state["patch_sha256"]` is the sha256 of the NORMALIZED diff bytes utf-8 (the diff that was actually applied);
- nothing else changes: same signatures, same messages with the marker "Previous diff failed", same state.json semantics, same exit codes, same artifact names.

Respond with EXACTLY ONE fenced ```python block containing the COMPLETE corrected file and NOTHING after it. Keep it <= 210 lines.
