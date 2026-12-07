# agent(WRK-02): replace hosted-Copilot executor with account-LLM executor — final report

- Task: WRK-02 (cut the Copilot CLI dependency; executor = account LLM through an OpenAI-compatible chat API)
- Executor: agent-worker:llm-cycle-002-20261208 (dispatcher claim, live lease, attempt 1)
- Base SHA: 262759d3460898c7e2c617d1a68d50b2c83386f7 (main)
- Source change (3 files): `execution/master-118/runtime/llm_agent.py` +287 (new), `execution/master-118/runtime/test_llm_agent.py` +187 (new), `.github/workflows/master118-agent-worker.yml` rewired (Copilot CLI + setup-node + COPILOT_GITHUB_TOKEN removed; account-LLM step added, GH_PAT reused, no new secrets)
- Tests: runtime 18/18 (9 dispatcher contract + 9 new llm_agent), smoke 3/3, master118 fsm 6/6, organism gate 7/7, manifest VALID: 26 tasks (cycles/WRK-02/test-results.txt)
- Protected paths touched at runtime: none (the workflow edit is the task content itself, applied under audit; the runtime gate still forbids agent diffs into `.github/workflows/` — see live-loop evidence below)

## Who wrote what (honesty ledger)

- The **executor was the account LLM** (glm-4-plus via chat completions). Every authoring call is retained: `llm/brief-*.md` (request side) + `llm/resp-*.json` (response side, with model/usage/content_sha256).
- The **operator** (orchestrating agent) performed only harness duties: extraction of fenced content, applying patches, running tests, feeding failures back, scaffolding the final test skeleton and the module skeleton structure, and a 3-line surgical insertion documented below. The operator did not author the module's logic, the tests' assertions, or the workflow rewrite beyond the listed scaffolding.

## Attempt ledger (authoring rounds)

| round | actor | artifact | outcome |
|---|---|---|---|
| A1 | executor (glm-4-plus) | brief-A → resp-A | llm_agent.py v1: compiles; 4 defects (getvalue() on file object, NameError previous_diff, weak protected-path parser, chat_with_retries returns dict not content) |
| B1 | executor | brief-B → resp-B | test file v1: nested-fence truncation, real syntax error (unbalanced brace line 166) |
| B2 | executor | brief-B2 → resp-B2 | full file, compiles, but 9/18 tests reference invented functions (update_issue, review_pull_request, …) — scope hallucination |
| B3 | executor | brief-B3 → resp-B3 | scope corrected to 9 tests; setUp/tearDown attr mismatch (temp_repo) errors every test |
| A2 | executor | brief-A2 → resp-A2 | TRUNCATED by output limit (finish_reason=length), scope drift (.env patterns) |
| A3 | executor | brief-A3 → resp-A3 | compiles; syntax error (positional after keyword) |
| A4 | executor | brief-A4 → resp-A4 | compiles; imports third-party `openai` |
| A5 | executor | brief-A5 → resp-A5 | compiles; signatures drifted (diff_protected(a,b), no attempts/test_cmd kwargs) — 9 errors |
| B4 | executor | brief-B4 → resp-B4 | imports third-party `git` (GitPython) |
| B5 | executor | brief-B5 → resp-B5 | stdlib-clean but renamed tests + invented class LLMAgent() |
| B6 | executor | brief-B6 (fixed skeleton) → resp-B6 | structure locked: exact 9 tests; 3 failures + 6 errors reveal module signature drift |
| A6 | executor | brief-A6 (fixed skeleton) → resp-A6 | signatures locked; 16/18 — both run_rounds tests fail: `corrupt patch` (LLM diffs without trailing newline) |
| A7 | executor | brief-A7 → resp-A7 | full-file emit collapsed again (dropped transport) — rejected |
| A8 | executor | brief-A8 → resp-A8 (diff) | surgical diff does not apply (hunk miscount) |
| A9 | executor | brief-A9 → resp-A9 (diff) | diff hallucinates an AgentState architecture — rejected |
| live loop | executor mechanism itself | llm-loop/round-{1,2,3}-* | **run_rounds executed for real** with z-ai transport: round 1 corrupt patch (operator's example hunk had wrong arithmetic — operator error recorded), round 2 hallucinated a React component, round 3 attempted `.github/workflows/ci.yml` (nonexistent) — **protected-path gate refused the write**. Loop honest-FAILED after 3 rounds; no tree changes |
| operator | operator:sandbox-z-20261208 | direct insert | 3-line normalization (`if not diff.endswith("\n"): diff += "\n"`) inserted after the protected-path gate; suite 18/18 |
| C | executor | brief-C → resp-C | workflow rewrite: diff vs old is EXACTLY the scoped removal of Copilot (verified by operator diff review) |

Net: the cycle proves the executor loop AND its safety gate live (a real injection attempt into `.github/workflows/` was blocked by `diff_protected`); convergence still required operator remediation — recorded, not hidden.

## What the shipped code does

1. `llm_agent.py` — stdlib-only OpenAI-compatible executor: `http_chat` (urllib, Bearer), injectable `transport`, `chat_with_retries` (retry on every exception, min(2**n,8) backoff, returns content string), `extract_diff` (fenced ```diff first, raw unified diff fallback), `diff_protected` (parses +++/---/diff --git, strips a//b/, ignores /dev/null), `run_rounds` (per-round artifacts round-N-{request,response,diff,apply.log,test.log}.json, git apply --check then apply, test loop with failure feedback, state.json on every exit path, newline normalization before apply), CLI with exit codes 0/2/3/4/5/6, api_key never logged or persisted.
2. `test_llm_agent.py` — 9 hermetic tests (temp git repos, fake transport, monkeypatch-by-assignment): extraction, protected paths incl. `a/` prefix, retry semantics, happy path two-round convergence, apply-failure feedback ("Previous diff failed" marker), protected-path refusal with clean tree.
3. `master118-agent-worker.yml` — executor step now: `python3 execution/master-118/runtime/llm_agent.py --task-file .agent-evidence/task.md --out-dir .agent-evidence/llm --rounds 3` with `LLM_API_KEY: ${{ secrets.GH_PAT }}`, `LLM_BASE_URL: https://models.github.ai/inference`, `LLM_MODEL: openai/gpt-4o-mini`. No new secrets (GH_PAT reused); provider is any OpenAI-compatible endpoint via env swap. All safety rails (manifest validation, dispatcher claim, evidence schema, protected-path refusal, PR identity checks upstream in the verifier) preserved byte-identically.

## Known limitations

- In Actions the default model is `openai/gpt-4o-mini` via GitHub Models; fine-grained PAT access to Models was NOT verifiable from the sandbox (the sandbox proxy fakes models.github.ai responses — recorded in the cycle chat), so first Actions run may need the model/base-url env swap; failure mode is a visible red step, not a silent fake.
- `llm_agent.py` applies diffs in the process cwd; the worker runs it at repo root by construction.
- The live loop did NOT converge autonomously on this cycle's own fix (3 honest failures incl. one blocked injection); the module's convergence quality across real tasks is exactly what independent verification and future cycles must measure.
