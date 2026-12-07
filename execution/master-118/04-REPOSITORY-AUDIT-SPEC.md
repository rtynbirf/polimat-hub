# Спецификация аудита 91 репозитория

Baseline matrix 2026-12-05: 91 repo, 90 active + 1 archived universal-agent. Это не live факт. На каждом запуске снять актуальную GitHub pagination, visibility, archived/fork, default branch и HEAD SHA.

## Обязательные поля записи
repo, observed_at, visibility, archived, fork, default_branch, head_sha, role, role_source, role_confidence, exception_class, AGENTS path/SHA, initiatives, README purpose, actual runtime evidence, workflows/triggers/permissions/latest run, open issues/PRs, branch protection observation, test commands/results, accessible security/dependency alerts, providers/consumers/contracts, findings, unknowns, limitations, auditor and auditor SHA.

## Проверки
1. README claims ↔ actual tree/code/workflows.
2. HEAD ↔ latest successful CI and deployed SHA where relevant.
3. Local AGENTS ↔ central law; no destructive overwrite.
4. Open PRs/issues, stale branches, unresolved blockers.
5. Reproducibility of test commands; distinguish SKIPPED/NOT_RUN/FAIL/PASS.
6. Security alerts only to the extent API permissions expose them; unavailable ≠ clean.
7. Role matrix and typed relations verified against code and consumers.
8. Visibility/data exposure review. Known concern: repo-doctrine is public while its docs describe private doctrine; escalate for human decision, do not toggle visibility.
9. Apply archived/fork/derived/pointer/sentinel exceptions.
10. Historical bundles are not substitutes for live HEAD.

## Coverage denominator
Report total discovered, accessible, inaccessible, active, archived, fork, excluded by class, complete, partial, not audited. Never report 91/91 PASS if repo inaccessible or required evidence absent.

## Severity
P0 privacy/secrets/data loss/source-of-truth compromise/unsafe production. P1 mission-critical path, contract mismatch, critical CI. P2 docs and non-blocking hygiene.

## Deliverables
Timestamped inventory JSON, repository audit JSONL, findings report, coverage JSON, checksums and workflow URL. No credentials or private content in artifacts.