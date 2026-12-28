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
| R-015 | P1 | Initiative registry | PR rtynbirf#17: реестр INITIATIVES.md + ссылка в AGENTS.md; финализирован OBSERVED-статусами пилота (коммит f6699f3c76 на ветке). | **CLOSED 2026-12-07** | **MERGED merge `508397cc7a`** — реестр на main; approvals не потребовались, CI-гейтов в репо нет (честно: прогонов не было). |
| R-016 | P1 | Local pointers | Пилот INIT-ORG-001 доведён: repo-doctrine#72 squash `ebeeec1892`; .github#30 squash `7997f9077f` (прогонов на head не было — UNKNOWN, не клейм); cell-swarm#31 merge `df5a5c4750` (шов пентады решён резолвером, ledger 27); polimat-hub#113 merge `a0b5a6f261` (CI 4/4 наблюдено); H-PE11-PHOENIX#14 squash `b8d0f94f31`; rtynbirf#17 merge `508397cc7a`. singulyar#124 — OPEN. | **PARTIALLY-CLOSED 2026-12-07** | Не сливать singulyar#124 до разбора красного oracle (R-017); следующая волна указателей 3–7 тел после этого. |

| R-017 | P1 | GitHub Actions / reusable ledger guard | На PR HEAD в rtynbirf#17, cell-swarm#31 и .github#30 workflow `летопись-страж` завершился `action_required` с 0 jobs; run metadata указывает reusable workflow `rtynbirf/assembly-protocol/.github/workflows/ledger-guard.yml@main`. Причина не подтверждена. | CONFIRMED observation / UNKNOWN cause | Проверить approval/policy reusable workflow в GitHub UI/настройках с полномочиями администратора; не считать эти проверки зелёными и не обходить гейт. |

| R-018 | P1 | polimat-hub / pentad ledger | `dm/state.json` на main и в PR #113 показывает `state=ОСТАНОВ`, `chain.ok=false`, `flags=[TAMPERED]`, note «цепочка порвана — автомат остановлен». Состояние присутствует в base main, то есть не возникло из-за текущего документационного PR; ветка PR содержит дополнительные append-записи в ledger. | CONFIRMED | Не переписывать журнал и не объявлять его исправленным. Проверить verify_chain и происхождение расхождения отдельной задачей; PR #113 не сливать до review влияния append-записей и применимых проверок. |

| R-019 | P1 | cell-swarm ↔ singulyar | `swarm.json` cell `singulyar` has `pin_ref=rumu`, pin `ea4126fe570484448f370852994dc258bbe2c831`; live GitHub API `singulyar/branches/rumu` returned `a844276fabf8d7573632d41781933549879580ce` on 2026-12-07. | CONFIRMED | Issue [cell-swarm#32](https://github.com/rtynbirf/cell-swarm/issues/32); run existing genome-drift workflow with `mode=fix`, then require final `genome_drift.py --check` success. No manual SHA edit. |
| R-017 | P1 | singulyar / cell-swarm | Oracle «Оракулы дома зелёные (sovereign check)»: rerun id `47703461724` на head `a206636825` singulyar#124 — FAILURE на шаге «Сверка пина тела» (живой пин из cell-swarm/swarm.json). При этом пин в swarm.json штатно приведён genome-drift (run `47705560195` success, пин `98126a3c…`). | CONFIRMED | Диагноз дрейфа такта: пин генома и проверка PR расходятся во времени. Разобрать шаг сверки (окно грейса/источник пина), затем singulyar#123, затем #124. Ручные правки SHA запрещены реестром INITIATIVES. |
| R-020 | P1 | Fleet / agent-instruction coverage | Аудит содержимого AGENTS.md 2026-12-15: 91/91 репо имеют файл; до патча 9 тел без ссылки на канон аккаунта (universal-agent — также без закона); 8 патчнуты тем же днём (SHA в реестре), universal-agent — архив (403, BLOCKER владельцу). 91/91 README/LICENSE/description/topics. | CONFIRMED | Реестр: .github → АУДИТ-ОХВАТА-AGENTS-2026-12-15.md (commit 6a7c945, закон дополнен статусом ПОДТВЕРЖДЁН 90/91). Решение владельца по universal-agent; повторный прогон аудита при изменении состава репо. |
| R-021 | P1 | universal-agent | Решение владельца 2026-12-15: репо распаковано (PATCH archived=false → 200). Причина архива (30.11, «музей/historical» по роль-матрице) не означала дубль: brain с 0.6.0 слит в polymath-multiagent/universal (agent-card.json: «слияние universal-agent»), архивное тело несёт уникальное происхождение (CHANGELOG, релизы, 52 теста). Восстановление до флотового стандарта: AGENTS.md канон-блок `8072e2bd`; Actions включены (были disabled_manually при архивации, все 8 workflow active); CI на `ec0df6a` зелёный 4/4 (ci 49515678596, witness 49515657848, CodeQL/Push-on-main 49515657749 — прежний красный 30.11 устранён: ruff E401/E702/E741 + пересборка манифеста T17, отставшего от README r29); РЕВО АВТОПИЛОТ перековал паспорт с полной историей `525a4925`; ruleset уже стоял (26897497); description/homepage восстановлены (PATCH 200). SSOT: index/projects.json `61af7e6` — запись вернулась (91 запись). | **CLOSED 2026-12-15** | Долг снят: охват AGENTS.md = 91/91 с канон-ссылкой и законом; флотовый стандарт 91/91. Дальше — общий часовой cron сам пересчитает STATUS.md. |


---

| R-022 | P0 | genesis-v05 / agent-pr-gate | На exact HEAD PR #291 8de217b70ccf... run 52252047605 SUCCESS, но current main agent_pr_gate.py (blob 5953bf655d58...) возвращает 0 для unmanaged branch до PAUSE/protected-path checks; ветка agent/genesis-r0-intent-spine-v11 не соответствует managed pattern. | CONFIRMED / BLOCKED 2026-12-28 | Исправлять только через существующий control-plane route #57/#70; добавить negative test для unmanaged agent branch under PAUSE; не считать этот gate run PASS enforcement. |
| R-023 | P0 | genesis-v05 / Intent Recovery | intent_envelope_v01.py принимает NOT_EXECUTED declaration по caller-supplied producer label + unkeyed digest; нет подписи или trusted identity lookup. Такая запись может быть сфабрикована и использована для redispatch. | CONFIRMED / BLOCKED 2026-12-28 | До интеграции существующего authenticated witness механизма сохранять UNKNOWN и блокировать redispatch; не создавать параллельный trust store. |
| R-024 | P0 | genesis-v05 / protected paths | PR #291 меняет AGENTS.md и .github/**, хотя AGENT_WORK_RULES.json относит эти пути к global_forbidden для обычного runtime PR. | CONFIRMED / BLOCKED 2026-12-28 | Удалить изменения из runtime diff или провести их по разрешённому governance маршруту; не обходить protected paths. |
| R-025 | P1 | genesis-v05 / media adapter ownership | media_adapters_v07.py и test_media_adapters_v07.py имеют одинаковые blob SHA в PR #291 и #295; workflow changes пересекаются, но не идентичны. | CONFIRMED / NEEDS-DECISION 2026-12-28 | Выбрать одного runtime owner; не сливать обе ветки независимо; workflow change маршрутизировать отдельно. |
| R-026 | P1 | genesis-v05 / R0 integration | PR #291: 141 commits ahead / 18 behind current main; 0 review submissions. Exact-HEAD watch tests pass, но интеграция с current main и независимая приёмка не подтверждены. | CONFIRMED / BLOCKED 2026-12-28 | Reconcile current main; повторить проверки на новом HEAD; получить независимый review. |
| R-027 | P1 | genesis-v05 / final media QA | FinalMasterQAWorker проверяет технические свойства мастера; VisualMediaQAWorker ловит ограниченные визуальные патологии. Семантическое содержание, идентичность, повествование и соответствие Intent не доказаны. | CONFIRMED / NOT COMPLETE 2026-12-28 | Не называть результат Verified Film; сохранить production pause до отдельного semantic QA и человеческой приёмки. |
