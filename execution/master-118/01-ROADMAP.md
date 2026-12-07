# Дорожная карта закрытия master issue #118

Сроки не назначаются до замера объёма и пропускной способности. Фазы запускаются по готовности входов; независимые задачи параллелятся только в изолированных ветках.

| Фаза | Gate | Результат | Условие выхода |
|---|---|---|---|
| Bootstrap | G0 | Live inventory и безопасная среда | Все страницы API, visibility/archive/fork/default branch/HEAD, недоступные явно указаны |
| Репо-аудит | G1 | Аудит всех baseline repos и новых обнаруженных | Record на каждый repo, исключения обоснованы, UNKNOWN видим |
| Контракты | G2 | Карта связей и ownership | Тип, provider/consumer, source SHA и contract evidence |
| Agent runtime | G3 | End-to-end dispatch | Task → executor → artifact → independent audit → receipt |
| Semantic Core | G4 | Версионированный semantic pipeline | IO contract, provenance, consent, UNKNOWN, golden/adversarial tests |
| Singulyar | G5 | Реальный пользовательский путь | Browser E2E, responsive, accessibility, offline, production SHA; device отдельно |
| Completion law | G6 | Rollout на применимые repos | Coverage manifest: local path+SHA, PR/merge SHA, CI и verifier |
| karta/SSOT | G7 | Перегенерированные проекции | Генератор воспроизводим, timestamp актуален, stale gate проверен |
| Финальная приёмка | G8 | Closure dossier | Все обязательные критерии PASS, независимый audit и human sign-off |

## Потоки
A Inventory/audit; B agent runtime; C Semantic Core; D Singulyar; E completion law; F typed contracts; G karta/SSOT; H independent verification. Потоки A–G идут параллельно при соблюдении зависимостей. H проверяет каждый gate и не является автором patch.

## Критический путь
G0 → G1 → G2 → G4 → G5 → G8. Потоки B/E/G выполняются параллельно, но не подменяют Semantic Core и Singulyar.

P0: privacy/secrets/data loss/SSOT corruption/production outage. P1: Semantic Core E2E, dispatch, Singulyar, critical contracts. P2: docs, map projections, hygiene. Roadmap пересчитывается после каждого gate и при изменении HEAD или внешних зависимостей.