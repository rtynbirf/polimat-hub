# Agent worker safety contract

This worker is manually dispatched by an authorized maintainer. Every run receives a fresh GitHub-hosted runner; no persistent workspace is reused.

## Execution protocol
1. Accept one bounded task ID and description.
2. Execute against an explicitly selected base branch.
3. Produce a minimal patch, run relevant tests, and record exact evidence.
4. Push a task-specific branch and open a PR. Never merge it.
5. Upload evidence as a workflow artifact.

## Trust boundaries
- A generated PR is a proposal, not acceptance.
- A separate reviewer must inspect the diff and independently rerun tests.
- The worker must not alter workflows, permissions, CODEOWNERS, branch protection, or security controls.
- No task may request secrets, cross-repository access, production access, deployment, or destructive operations.
- Workflow dispatch is deliberately manual; no issue-label or untrusted PR event may trigger code execution.
- GitHub token is scoped to this repository's contents and pull requests for the lifetime of the job.
- The hosted runner is ephemeral, but this is not a hardened VM sandbox against all kernel-level or supply-chain threats.
- Never put credentials or sensitive task payloads in artifacts.

## Required repository configuration
The GitHub Copilot CLI must be available to the repository's authorized Actions identity. If the CLI prompts for interactive authentication or the organization blocks it, the run must fail closed. Do not add a PAT or broad personal token as a workaround.

## Independent verification model
- Proposed (untrusted) code is never executed in a privileged workflow. PR-head tests run exclusively in pull_request-triggered CI, GitHub's native sandbox for untrusted code.
- The independent verifier runs only on the trusted default branch: it validates the evidence bundle as data (JSON schema, digests), re-checks PR identity via API against the pinned head SHA, waits for the pinned head's check-runs, and records the verdict in the dispatcher snapshot. It never checks out or executes the task PR head.
- The evidence bundle includes `patch.diff` and `patch.sha256`; the verifier recomputes the digest before trusting the submission.

## Acceptance
A task is not DONE when the worker opens a PR. It remains SUBMITTED until an independent reviewer verifies the exact base SHA, patch digest, test results, and PR head SHA, then records PASS/FAIL/BLOCKED.


## Credential and tool boundary

- The source checkout has `persist-credentials: false`; the publishing `github.token` is exposed only to the later publication step, never to the Copilot step.
- Copilot CLI authentication requires `COPILOT_GITHUB_TOKEN` in the Copilot process environment. Because same-user child processes may inherit that environment, this is **not** a hard secret-isolation boundary. Treat the configured secret as an agent-visible credential; do not use a personal PAT, repository-write token, cloud credential, or deployment secret for it.
- Copilot runs only with a bounded tool set and assisted approval; blanket `--allow-all-tools` is prohibited. Shell permissions are restricted to the explicitly configured test and Git operations; direct push is denied.
- If repository policy requires that no model-controlled process can read any credential, this workflow is NOT approved for production execution until authentication is moved behind a trusted broker or isolated runner boundary.
- Never claim the runner is a hardened sandbox. The agent output is untrusted until independent review.
