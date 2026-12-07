# WBS — полная декомпозиция

| ID | Приоритет | Поток | Работа | Зависимости |
|---|---|---|---|---|
| INV-01 | P0 | A | Live inventory, pages, metadata, HEAD SHA | — |
| INV-02 | P1 | A | Сверка inventory ↔ index ↔ matrix ↔ karta | INV-01 |
| AUD-01 | P1 | A | Audit records для всех repos: AGENTS, CI, issues/PR, tests, security metadata, role | INV-01 |
| AUD-02 | P1 | A | Defect register P0/P1/P2, owner, evidence | AUD-01 |
| INT-01 | P1 | F | Typed graph контрактов и зависимостей | AUD-01 |
| INT-02 | P1 | F | Boundary reviews и consumer tests | INT-01 |
| AGT-01 | P1 | B | Инвентаризация реального agent runtime и permissions | INV-01 |
| AGT-02 | P1 | B | End-to-end task dispatch + independent audit | AGT-01 |
| AGT-03 | P1 | B | Retry/timeout/lease/idempotency/recovery gaps | AGT-02 |
| SEM-01 | P1 | C | Карта существующих Semantic Core компонентов | AUD-01 |
| SEM-02 | P1 | C | Согласованный versioned semantic IO contract | SEM-01 |
| SEM-03 | P1 | C | Golden/adversarial/mutation corpus | SEM-02 |
| SEM-04 | P1 | C | Semantic Core ↔ Singulyar E2E integration | SEM-03, INT-01 |
| SIN-01 | P1 | D | Live Singulyar HEAD, PRs, Pages deployed SHA | INV-01 |
| SIN-02 | P1 | D | Исправить блокеры существующих #127/#128/#134 | SIN-01 |
| SIN-03 | P1 | D | Browser/responsive/accessibility/offline E2E | SIN-02, SEM-04 |
| SIN-04 | P1 | D | Production readback и real-device verification | SIN-03 |
| LAW-01 | P1 | E | Проверить .github#31, factum#4 и canonical law | INV-01 |
| LAW-02 | P1 | E | Pilot и additive rollout на применимые repos | LAW-01, AUD-01 |
| LAW-03 | P1 | E | Coverage report и drift gate | LAW-02 |
| MAP-01 | P1 | G | Перегенерация karta из актуального SSOT | INV-02 |
| MAP-02 | P2 | G | Stale detection и scheduled refresh | MAP-01 |
| SYS-01 | P1 | H | Независимый red-team аудит всех claims/evidence | Все потоки |
| SYS-02 | P1 | H | Closure dossier и human sign-off | SYS-01 |

## Definition of Ready
Есть целевой repo/path, актуальный base SHA, прочитанные локальные инструкции, входы, зависимости, проверяемая acceptance, риск и rollback.

## Definition of Done
PR merged или иной утверждённый delivery; проверки пройдены на merge SHA; independent verifier PASS; evidence bundle опубликован; риски отражены; связанная issue обновлена. Production/device требуют readback/операторского подтверждения.

Один агент — одна bounded task. Один writer на scope. Межрепозиторные изменения — contract-first. Новые дефекты регистрируются отдельными задачами с ID и связью с #118.