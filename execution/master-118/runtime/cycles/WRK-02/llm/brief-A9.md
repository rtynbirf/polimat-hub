Previous diff failed.

APPLY OUTPUT:
error: patch failed: execution/master-118/runtime/llm_agent.py:149
error: execution/master-118/runtime/llm_agent.py: patch does not apply

Your hunk line numbers/context do not match the real file. Recount the hunk headers from the excerpt (the normalization lines go AFTER `return finish(state, out_dir)` and its following blank line, BEFORE the `# Write diff` comment) and produce a corrected full unified diff for the same surgical task. The diff MUST apply cleanly with `git apply` against the current file. Respond with EXACTLY ONE fenced ```diff block and NOTHING after it.
