Micro-task on file execution/master-118/runtime/llm_agent.py (a stdlib-only executor module; the ONLY public functions are diff_protected, extract_diff, http_chat, chat_with_retries, run_rounds and main; there are NO classes, NO AgentState, NO repository normalization concept — do not invent any).

Bug: diffs produced by the LLM often lack a trailing newline, and `git apply` rejects them with "corrupt patch". Required: normalize the diff INSIDE run_rounds, after the protected-path check and before writing round-N.diff / running `git apply`.

The current code region in run_rounds reads EXACTLY (copy context verbatim into your patch):

--- /dev/null
+++ b/execution/master-118/runtime/llm_agent.py
@@ -148,6 +148,10 @@
             protected = diff_protected(diff)
             if protected:
                 state["error"] = "Protected paths hit: " + ", ".join(protected)
                 return finish(state, out_dir)
+            # Normalize: LLM diffs often miss the trailing newline; git apply needs it
+            if not diff.endswith("\n"):
+                diff += "\n"
             
             # Write diff
             with open(out_dir / f"round-{round_num}.diff", "w") as f:

That is the WHOLE change: 3 inserted lines (2 code lines + 1 comment) plus correct context lines. Nothing else may change. The patch must apply cleanly with `git apply` against the current working tree.

Respond with EXACTLY ONE fenced ```diff block containing the unified patch and NOTHING after it.
