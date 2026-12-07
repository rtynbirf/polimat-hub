# ТЗ: rollout completion law

## Источники
Проверить live state и diffs .github#31, factum#4, canonical rtynbirf/.github/REPOSITORY_LAW.md, INITIATIVES и локальные AGENTS. Не создавать конкурирующий закон в polimat-hub.

## Rollout
1. Составить применимость из live inventory и role matrix.
2. Исключения (archived, fork, derived/read-only, pointer, sentinel) доказать отдельно.
3. Pilot на трёх типах: runtime/code, product/UI, knowledge/derived.
4. Сверить канон с локальными инструкциями; сохранить уникальные положения.
5. Открыть отдельный PR в каждый применимый repo или однозначно ограниченную группу.
6. Добавить ссылку на канон, DoR/DoD, evidence receipt и запрет ложного DONE.
7. Запустить local tests, CI и independent verification.
8. Собрать manifest: repo, class, applicable, path, blob SHA, PR, merge SHA, CI run, verifier verdict, exception reason.
9. Повторно просканировать; drift создаёт issue, не исправляется тихо.

## Coverage
coverage = compliant_applicable_repos / all_applicable_repos. Публиковать числитель, знаменатель, исключения и UNKNOWN. 100% допустимо только при доказанном полном знаменателе.

## Acceptance
Pilot принят; каждый применимый repo имеет PR/merge SHA и CI evidence; исключения доказаны; mutation test подтверждает drift detection; protection не обходился.