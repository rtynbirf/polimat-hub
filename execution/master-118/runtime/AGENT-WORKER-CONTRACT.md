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

## Acceptance
A task is not DONE when the worker opens a PR. It remains SUBMITTED until an independent reviewer verifies the exact base SHA, patch digest, test results, and PR head SHA, then records PASS/FAIL/BLOCKED.


## Credential isolation invariant

The Copilot process MUST NOT receive `GH_TOKEN`, `GITHUB_TOKEN`, PATs, cloud credentials, or deployment secrets. The worker's source-editing step runs with checkout credentials disabled and no publishing token in its environment. A later, separate publication step receives only the short-lived workflow token to push the already-produced patch and open the PR. Never use a personal access token to work around missing Copilot CLI authentication. The agent output is untrusted until independent review.
