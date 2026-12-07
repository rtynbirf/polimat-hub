# Исполнительный пакет master issue #118

Версия 1.0 · 2026-12-07 · READY FOR EXECUTION / NOT DONE
Родитель: https://github.com/rtynbirf/polimat-hub/issues/118

Пакет превращает master issue #118 в исполняемый граф задач для специализированных агентов. polimat-hub хранит план, evidence и интеграционные решения; изменения вносятся в существующие репозитории. Пакет не объявляет незавершённую работу выполненной.

- 00-CHARTER.md — устав и полномочия.
- 01-ROADMAP.md — фазы и ворота.
- 02-WORK-BREAKDOWN.md — WBS, DoR/DoD.
- 03-AGENT-CONTRACT.md — роли и handoff.
- 04-REPOSITORY-AUDIT-SPEC.md — аудит всех репозиториев.
- 05-SEMANTIC-CORE-SINGULYAR.md — Semantic Core ↔ Singulyar.
- 06-COMPLETION-LAW-ROLLOUT.md — rollout закона завершённого результата.
- 07-EXECUTION-FSM.md — конечный автомат.
- 08-EVIDENCE-SCHEMA.json — JSON Schema receipt.
- 09-ACCEPTANCE.md — критерии закрытия.
- tasks.json — машиночитаемый граф задач.

Агент берёт только READY задачу, проверяет зависимости, актуальный HEAD и локальные инструкции; выполняет ограниченный scope; открывает PR; прикладывает evidence; передаёт независимому аудитору. BLOCKED/UNKNOWN не равны DONE.

Архитектурные источники: ../../ARCHITECTURE-ACCOUNT-ORGANISM-v2.md, ../../REPOSITORY-ROLE-MATRIX-2026-12-05.md и master issue #118. Матрица 2026-12-05 — baseline, не live inventory.