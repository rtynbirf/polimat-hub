# Конечный автомат исполнения

## Task states
NEW → DISCOVERED → READY → CLAIMED → EXECUTING → SUBMITTED → VERIFYING → DONE. Дополнительные: BLOCKED, AWAITING_HUMAN, FAILED, CANCELLED, SUPERSEDED.

## Guards
- NEW→DISCOVERED: task schema valid, source issue/repo exist.
- DISCOVERED→READY: DoR passed, dependencies DONE, current base SHA captured.
- READY→CLAIMED: exclusive lease; no active writer for scope.
- CLAIMED→EXECUTING: role authorized, instructions read, least privilege.
- EXECUTING→SUBMITTED: PR exists, tests recorded, no secret blocker.
- SUBMITTED→VERIFYING: evidence complete, independent auditor assigned.
- VERIFYING→DONE: all acceptance PASS on exact SHA; no mandatory unknowns.
- Any→BLOCKED: missing access/input or failed guard.
- Any→AWAITING_HUMAN: consent, visibility, production, device, legal or policy decision.
- VERIFYING→FAILED: reproducible acceptance failure.
- FAILED→READY: repair plan approved, retry budget available, base SHA refreshed.
- BLOCKED→DISCOVERED: blocker removed and evidence refreshed.
- DONE→DISCOVERED: drift/regression creates a new task; preserve old receipt.

## Global FSM
BOOTSTRAP → INVENTORY → AUDIT → CONTRACTS → DISPATCH → INTEGRATE → VERIFY → RELEASE → QUIESCENT. Safety incident → HALT_SAFE. Human approval boundary → WAIT_HUMAN. Gate failure returns to owning phase with defect task.

## Retry/idempotency
Every task has attempt, max_attempts, lease expiry and idempotency key. Retry transient errors only; validation/security/semantic failures require repair. Expired lease reclaimed only after checking no live writer. Side effects require pre/post readback. Never auto-retry irreversible action.

## Automatable / human-gated
Automatable: inventory, diff, task routing, lease, CI, tests, schema validation, evidence collection, drift alerts, read-only audits. Human-gated: production, devices, consent, visibility, legal decisions and final closure unless explicit approved policy exists.

## Implementation boundary
Use existing polymat-hive, polymath-multiagent, domovoy-ritual, factum, lex-naturae and khozyain after source audit. This FSM is target specification, not proof all transitions already exist. Gaps become scoped implementation tasks.

## Реализованный локальный механизм
В этом PR добавлен tools/master118_fsm.py: он валидирует статусы, зависимости и циклы, вычисляет dependency-clear READY queue и выводит JSON snapshot. Он read-only: не меняет task state, не claim-ит задачу и не запускает удалённого агента. Тесты: tests/test_master118_fsm.py; smoke workflow запускает их. Remote dispatch/lease persistence/agent execution остаются отдельным незакрытым объёмом AGT-02/AGT-03.
