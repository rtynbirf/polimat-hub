# 03 — Реестр аудита и рисков

Статусы: **CONFIRMED** — подтверждено чтением/ответом API на дату среза; **NEEDS-RECHECK** — перепроверить живое состояние; **UNKNOWN** — данных нет; **DECISION-REQUIRED** — требуется решение владельца.

| ID | Приоритет | Область | Наблюдение | Статус | Следующий шаг |
|---|---|---|---|---|---|
| R-001 | P0 | repo-doctrine | Репозиторий обнаружен публичным, хотя документация описывает его как приватный | CONFIRMED / DECISION-REQUIRED | Подготовить варианты и последствия; ничего не менять без отдельного решения |
| R-002 | P1 | .github | README сообщает 88/87, live inventory был 91/90 | CONFIRMED / NEEDS-RECHECK | Найти источник счётчика, переснять и исправить после определения SSOT |
| R-003 | P1 | index | 90 уникальных ACTIVE descriptors соответствовали 90 активным репозиториям; 1 архивный отсутствовал в active index | CONFIRMED / NEEDS-RECHECK | Пересверить все SHA/ref и актуальность статусов |
| R-004 | P1 | karta | Issues #24/#26/#27 сообщают дрейф commits_total генератора/API | CONFIRMED | Воспроизвести на одном repo, проверить pagination/cache/rate limit/time window |
| R-005 | P1 | repo-doctrine | Issues #68/#70 содержат одинаковое описание 204 проблемных pin | CONFIRMED / NEEDS-RECHECK | Сравнить скан-время, pin list, comments; определить один canonical tracking issue |
| R-006 | P1 | polimat-hub | PR #109 и #110 были открыты; по 4 CI checks успешно на момент проверки | CONFIRMED / NEEDS-RECHECK | Повторно проверить diff, base freshness, review, checks |
| R-007 | P1 | polimat-hub | В журнале упомянута ветка feat/account-organism-architecture-2026-12-05, прежний точечный поиск не нашёл её | UNKNOWN | Проверить refs и историю журнала; не делать вывод о потере ветки без доказательств |
| R-008 | P2 | Fleet | Полный workflow inventory 91 репозитория не завершён | UNKNOWN | Собрать по репозиториям и workflows с pagination |
| R-009 | P2 | Fleet | Полная проверка tests/build/runtime не проводилась | UNKNOWN | Классифицировать проекты по стеку/критичности и запускать применимые проверки |
| R-010 | P2 | GitHub governance | Состояние rulesets/branch protection для всех репозиториев не подтверждено | UNKNOWN | Проверить там, где разрешено; 403/недоступность не интерпретировать как отсутствие защиты |
| R-011 | P3 | Semantic Core ↔ Singulyar | Документы PR #109 указывают, что bridge runtime ещё не реализован и CI не доказывает интеграцию | CONFIRMED as documented claim / NEEDS-RECHECK | Найти runtime contract, integration tests и trace; отделить planned от implemented |
| R-012 | P3 | Site ↔ repositories | PR #110 описывает evidence-only crosswalk и расхождения registry/sitemap/navigation | NEEDS-RECHECK | Проверить актуальный diff и согласовать типизированные связи |

## Формат новых записей

Добавлять строки, не переписывать историю. Каждая запись должна иметь:

- ID, приоритет, репозиторий/подсистема;
- точное наблюдение без оценочных формулировок;
- статус проверки и дату;
- evidence URL + SHA/issue/PR/run ID;
- влияние и вероятность;
- owner/orbit или UNKNOWN;
- следующее действие и критерий закрытия;
- связанные задачи, чтобы не плодить дубликаты.

## Ключ backlog

Использовать уникальный ключ `owner/repo#number`. Не суммировать contribution activity как backlog. Не закрывать duplicate-candidate, пока не подтверждены одинаковая причина, период и набор доказательств.
