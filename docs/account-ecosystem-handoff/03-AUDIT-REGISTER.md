# 03 — Реестр аудита и рисков

Статусы: **CONFIRMED** — подтверждено чтением/ответом API на дату среза; **NEEDS-RECHECK** — перепроверить живое состояние; **UNKNOWN** — данных нет; **DECISION-REQUIRED** — требуется решение владельца.

| ID | Приоритет | Область | Наблюдение | Статус | Следующий шаг |
|---|---|---|---|---|---|
| R-001 | P0 | repo-doctrine | Репозиторий обнаружен публичным, хотя документация описывает его как приватный | CONFIRMED / DECISION-REQUIRED | Подготовить варианты и последствия; ничего не менять без отдельного решения |
| R-002 | P1 | .github | README сообщает 88/87, live inventory был 91/90 | **FIXED 2026-12-07** | Счёт 91/90/85 @2026-12-07 записан в маркере ФОРЖ:АККАУНТ с источниками (squash `24a7fd9a21`) |
| R-003 | P1 | index | 90 уникальных ACTIVE descriptors соответствовали 90 активным репозиториям; 1 архивный отсутствовал в active index | CONFIRMED / NEEDS-RECHECK | Пересверить все SHA/ref и актуальность статусов |
| R-004 | P1 | karta | Issues #24/#26/#27 сообщают дрейф commits_total генератора/API | CONFIRMED | Воспроизвести на одном repo, проверить pagination/cache/rate limit/time window |
| R-005 | P1 | repo-doctrine | Issues #68/#70 содержат одинаковое описание 204 проблемных pin | CONFIRMED / NEEDS-RECHECK | Сравнить скан-время, pin list, comments; определить один canonical tracking issue |
| R-006 | P1 | polimat-hub | PR #109 и #110 были открыты; по 4 CI checks успешно на момент проверки | **PARTIALLY-CLOSED 2026-12-07** | #109 MERGED `e4d3c94a19` (CI 4/4 наблюдено, шов пентады решён: ledger 41); #110 — DRAFT, review следующей волной |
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
| R-009 | P2 | Fleet | 134 открытых PR = 119 dependabot + 15 содержательных (6 ready / 9 draft), срез 2026-12-07 | CONFIRMED | Сливать ready по одному с наблюдением CI: singulyar #113→#114, nemoy-svidetel #5, polymat-hive #21, затем singulyar #124; dependabot — волнами по репо |
| R-010 | P1 | singulyar | EIR/semantic-core поток: #113 ready, #114 ready (поверх #113), #119/#120 draft (ядро сохранения смысла v0.1), #123 draft (CI cancelled≠green) | CONFIRMED | Держать порядок #113→#114→(#119,#120,#123), не сливать draft без review |

| R-013 | P1 | Fleet / agent discovery | На срезе 2026-12-07 GitHub API вернул 91 репозиторий; fetch корневого AGENTS.md успешен во всех 91. Это подтверждает наличие локальных инструкций, но не чтение всех правил и не наличие общего указателя во всех телах. | CONFIRMED | Пилот 3–7 репозиториев по протоколу §4; проверить локальные ограничения, затем расширять волнами. Сверить указатели по точным веткам/PR; архивный universal-agent не менять. |
| R-014 | P1 | Account SSOT | Найдены действующие SSOT: index/projects.json (90 активных записей), REPOSITORY-ROLE-MATRIX-2026-12-05.md (91 уникальный орган), handoff package и account AGENTS. Параллельная карта не нужна. | CONFIRMED | Расширять существующие SSOT; не создавать отдельную карту. Реестр инициатив предложен в PR [rtynbirf#17](https://github.com/rtynbirf/rtynbirf/pull/17), пока не merged. |
| R-015 | P1 | Initiative registry | PR rtynbirf#17 открыт; head 8a2f67190858956d43e5987f06fa74ae53f5e225; четыре workflow runs завершились action_required. | CONFIRMED | Не считать проверки зелёными; выяснить approval/required-action, повторно проверить точный SHA после действий. |
| R-016 | P1 | Local pointers | PR cell-swarm#31 и repo-doctrine#72 открыты; workflow runs на проверенных HEAD завершились success. PR singulyar#124 открыт; sovereign/oracle check failure, остальные перечисленные checks success. | CONFIRMED | Не сливать автоматически. Продолжить пилот, провести review diff и устранить/объяснить oracle failure; обновить ссылки после слияния registry PR. |

| R-017 | P1 | GitHub Actions / reusable ledger guard | На PR HEAD в rtynbirf#17, cell-swarm#31 и .github#30 workflow `летопись-страж` завершился `action_required` с 0 jobs; run metadata указывает reusable workflow `rtynbirf/assembly-protocol/.github/workflows/ledger-guard.yml@main`. Причина не подтверждена. | CONFIRMED observation / UNKNOWN cause | Проверить approval/policy reusable workflow в GitHub UI/настройках с полномочиями администратора; не считать эти проверки зелёными и не обходить гейт. |

| R-018 | P1 | polimat-hub / pentad ledger | `dm/state.json` на main и в PR #113 показывает `state=ОСТАНОВ`, `chain.ok=false`, `flags=[TAMPERED]`, note «цепочка порвана — автомат остановлен». Состояние присутствует в base main, то есть не возникло из-за текущего документационного PR; ветка PR содержит дополнительные append-записи в ledger. | CONFIRMED | Не переписывать журнал и не объявлять его исправленным. Проверить verify_chain и происхождение расхождения отдельной задачей; PR #113 не сливать до review влияния append-записей и применимых проверок. |

| R-019 | P1 | cell-swarm ↔ singulyar | `swarm.json` cell `singulyar` has `pin_ref=rumu`, pin `ea4126fe570484448f370852994dc258bbe2c831`; live GitHub API `singulyar/branches/rumu` returned `a844276fabf8d7573632d41781933549879580ce` on 2026-12-07. | CONFIRMED | Issue [cell-swarm#32](https://github.com/rtynbirf/cell-swarm/issues/32); run existing genome-drift workflow with `mode=fix`, then require final `genome_drift.py --check` success. No manual SHA edit. |
