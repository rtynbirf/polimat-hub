# 00 — Состояние аккаунта на момент передачи

**Дата среза:** 2026-12-06  
**Класс данных:** наблюдения из read-only проверки; изменяемое состояние должно быть перепроверено перед действием.

> **Обновление 2026-12-15 (срез 13):** флот 91/91 активных (`universal-agent` распакован 2026-12-15, срез 11); `index/projects.json` — 91 запись ACTIVE; реестр инициатив `INITIATIVES.md` — на main `rtynbirf/rtynbirf` (rtynbirf#17); указатель на реестр — в 91/91 корневых AGENTS.md (волна ×84, срез 13); INIT-S-001: оракул-нить закрыта (singulyar#253 squash `4ab8d8a336`, пин `d5b1d50d…` == HEAD rumu, dispatch `49578311920` green). P0/P1 ниже — датированные сигналы 2026-12-06; их текущий статус смотреть в срезах 08–13. Свежие срезы: 10–13 (2026-12-15).

## 1. Инвентаризация

| Показатель | Наблюдение | Интерпретация |
|---|---:|---|
| Доступные репозитории владельца | 91 | Последняя выборка списка репозиториев |
| Активные репозитории | 90 | Не архивированы |
| Архивные | 1 | `universal-agent` |
| Записи в `index/projects.json` | 90 | Уникальные ID, все `ACTIVE` |
| Расхождение состава index ↔ active fleet | Не обнаружено | Архивный репозиторий не входит в активный SSOT |

Это подтверждает структурное соответствие активного списка и индекса на момент чтения, но не подтверждает свежесть каждого commit SHA, release, dependency pin или runtime-состояния.

## 2. Главные подтверждённые сигналы

### P0 — несоответствие заявленной и фактической видимости

`repo-doctrine` обнаружен как публичный репозиторий, тогда как его документы описывают его как приватную конституцию/внутренний источник правил. Это риск раскрытия внутренних процедур и расхождение документации с настройкой.

**Решение не принято.** В рамках этой работы видимость не менялась. Следующий исполнитель должен представить владельцу варианты и последствия; изменение видимости требует отдельного явного решения владельца.

### P1 — устаревшая сводка в .github

Корневая сводка `.github/README.md` говорит о 88 репозиториях / 87 активных, тогда как последняя выборка показывает 91 / 90. Обновить после повторной сверки и определить источник числа, чтобы оно не устаревало снова.

### P1 — карта и генератор

В `karta` зафиксированы повторяющиеся сигналы о расхождении генератора и API по `commits_total` (issues #27, #26, #24). Есть PR #28 по аудиту дверей Singulyar и PR #25 по обновлению Dependabot `upload-artifact`. Не считать повторяющиеся issues автоматически дублями, пока не сопоставлены даты, логи и причины дрейфа.

### P1 — повторяющиеся сигналы пинов

В `repo-doctrine` открытые issues #70 и #68 описывают одинаковый сигнал: 204 проблемных pin при 1458 канонических и 90 публичных репозиториях. Считать их потенциально дублирующимися, но не закрывать автоматически: проверить периоды сканирования, состав pin и историю комментариев.

### Архитектурная документация

- `polimat-hub/ARCHITECTURE-ACCOUNT-ORGANISM-v2.md` описывает целевую архитектуру, где Semantic Core — смысловой центр, а карта аккаунта — средство, а не конечная цель.
- `polimat-hub/REPOSITORY-ROLE-MATRIX-2026-12-05.md` содержит 91 уникальную запись и покрывает 90 активных + 1 архивный репозиторий.
- `polimat-hub/RESTRUCTURE-LOG.md` фиксирует структурный проход и проверки дерева/README/AGENTS, но не полный аудит исходников, тестов и runtime.
- В `polimat-hub` открыты PR #109 (Semantic Core) и #110 (site ↔ repository crosswalk). На момент прошлой проверки у обоих было по четыре успешных CI-проверки. Состояние перепроверить перед решением.

## 3. Открытые сигналы, которые нельзя смешивать

- GitHub activity показывает вклад/активность, а не число открытых задач.
- Значение «286 opened other issues in 42 repositories» не является доказанным текущим backlog.
- Ранее найденные 23 issue — только результат конкретного поиска owner-authored issues, не полное число открытых issues аккаунта.
- Для реального backlog нужен отдельный поиск `is:open` по всем доступным репозиториям с дедупликацией по repository + issue number.

## 4. Что ещё UNKNOWN

- Полный перечень открытых issues/PR по всем 91 репозиториям и их приоритеты.
- Свежесть каждого SHA/pin из `index/projects.json` относительно HEAD целевого репозитория.
- Состояние всех Actions workflows, secrets references, rulesets и branch protection.
- Реальные тесты и runtime для каждого проекта.
- Причина дрейфа генератора/API в `karta`.
- Актуальность ветки `feat/account-organism-architecture-2026-12-05`, упомянутой в журнале, но не найденной при прежней точечной проверке.
- Фактическое состояние PR #109/#110 на момент следующего запуска.

## 5. Приоритетные репозитории для первого прохода

1. `repo-doctrine` — источник правил, несоответствие видимости, pin drift.
2. `polimat-hub` — архитектурный центр, матрица ролей, журнал, текущие PR.
3. `index` — активный SSOT и свежесть pin/SHA.
4. `karta` — проекция флота, генератор/API drift.
5. `noosetka`, `inv-automat`, `hologram`, `nemoy-svidetel`, `khozyain` — health, inventory, integrity, provenance и account-state контуры.
6. `singulyar` и Semantic Core — проверка связки смыслового ядра с пользовательским продуктом.

## 6. Доказательства

Источники внутри GitHub, которые следующий исполнитель должен повторно открыть и зафиксировать актуальные SHA/URL:

- `polimat-hub/ARCHITECTURE-ACCOUNT-ORGANISM-v2.md`
- `polimat-hub/REPOSITORY-ROLE-MATRIX-2026-12-05.md`
- `polimat-hub/RESTRUCTURE-LOG.md`
- `index/projects.json`
- `karta/README.md`, `.github/README.md`
- `repo-doctrine/04-конвенции-агентов.md`
- `repo-doctrine/20-грабли-и-золотая-середина-агентов-2026-11-09.md`
- `repo-doctrine/05-аварийные-процедуры.md`

Все числа выше — датированный снимок, не вечные константы.

---

## 7. Дополнение среза 14 (2026-12-15, вечер) — приёмка INIT-ORG-001/INIT-S-001 и догон 5 high-алертов

- **INIT-ORG-001 → ACCEPTED** (приёмка воля владельца делегирована агенту): свип contents API — указатель `INITIATIVES.md` в корневых AGENTS.md **91/91** тел (не 84: волна ×84 + 7 пилотных с индивидуальными секциями); blob-SHA каждого тела в реестре приёмки (метод идемпотентного sweep записан в реестре).
- **Догон 5 high-алертов dependabot исполнен и верифицирован:** ws GHSA-37g9-w4hg-h9qr — singulyar#254 MERGED squash `43a8b62ec1` (ws 8.22.2→8.23.2 ×4 LINK + server лочфайл сведён с манифестом); DEP#1/#2/#3/#6/#7 state=fixed (fixed_at 2026-12-15T17:01Z); открытых dep-алертов singulyar = 0 (OBSERVED).
- **INIT-S-001 пилот §7 исполнен:** singulyar#255 MERGED squash `cf8bc35b5e68` — карточки §4 (хаб ·00 KEEP; ЛАДОМ ·31 KEEP + риски CSP/вес; EMERGENT prototype KEEP-UNKNOWN, 0 входящих в дереве); живая сверка счётчиков: HTML 102 (+3 к ТЗ-снимку), реестр 53, маршруты 52/52, вне-реестровых 50, удалённых 0. Вердикт §7: reconciled — ВЫПОЛНЕН; карточки 3/102; трассировка/карта/ADR не начаты → ACTIVE. CI head `01fb2b0a670d` 15/15, oracle success (M-11 OBSERVED). Пин генома сведён штатно (genome-drift mode=fix run `49599725630` success).
- **Ключ-носитель:** токен из сессии истёк (401) → владелец выдал живой ghp_-ключ; discipline носителя — территория владельца (табу-запрет на тему ключа соблюдён: секреты не печатались).


## 8. Срез 15 (2026-12-18) — INIT-GEN-001 и интеграция AAPS × GENESIS

- По прямому мандату создана новая каноническая инициатива [INIT-GEN-001](https://github.com/rtynbirf/rtynbirf/pull/24); PR пока draft. В реестре зафиксированы роль-границы GENESIS, COMMONS, TaskGraph, Polymath OS, global-practice-atlas, polymath-gen, polymath-multiagent и polymat-hive.
- Пользовательский вход [Singulyar index.html](https://github.com/rtynbirf/singulyar/blob/main/index.html) (blob `44208e87`) подтверждает offline-first/CSP `connect-src 'self'`, локальные ресурсы и отдельную детскую дверь «А ПОЧЕМУ?» ·777. Это входная поверхность, а не доказательство runtime-готовности всего флота.
- [GENESIS integration PR #104](https://github.com/rtynbirf/genesis-v05/pull/104) — draft, HEAD `89a933efb8f5b10c23cbb1e905384c582f8199c9`, mergeable=true, не слит. Старый #98 закрыт как superseded; обе исходные ветви сохранены родителями интеграционного коммита.
- На точном HEAD `89a933e` применимые CI workflow завершились SUCCESS: Genesis watch 50384931164; WTIE tests 50384938552; AAPS read-only integration 50384938646; target blueprint 50384938538; source drift 50384938526; production validation 50384938521; Pentad PR verification 50384938531; agent PR gate 50384938580.
- AAPS snapshot: 3 продукта; 24 gate records (20 PASS, 4 NOT_STARTED); 111 evidence references; 88 уникальных evidence files; 0 missing/empty files. Purpose Charter и Audience Profile — `NEEDS_HUMAN_REVIEW`, не утверждены.
- Source coverage: 1,585 registry positions; 215 review candidates / 215 first-pass assessments; 213 first-pass semantic assessments source positions, 1,372 ещё не оценены. Проверка 1,585 immutable source entries не означает семантическую оценку всех 1,585.
- Pentad branch reconciliation: общий префикс 249, затем 3 и 10 параллельных записей; обе истории сохранены. Stateful Pentad writer теперь работает только на `main`; PR получает read-only verify.
- Полный аудит 91 репозитория не выполнен. В этой сессии изучены центральные governance/runtime/knowledge/media роли и Singulyar entry point; остальным телам не приписывается проверенная готовность.
- Следующий шаг: человеческая проверка позиций 2 и 3; затем строго по порядку позиция 4 (DACE). Контрольная анимационная сцена ещё не произведена.


### Pentad integrity follow-up (R-018 / 2026-12-18)
- Rechecked base `main`: `dm/ledger.jsonl` has 166 physical entries; `verify_chain` stops at entry 40. The entry at physical index 40 stores `n=32`; the next stores `n=33`; physical index 42 resumes at `n=42`. `dm/state.json` reports `chain.ok=false`, `n=40`, `flags=[TAMPERED]`, `state=ОСТАНОВ`. This is pre-existing on main and already tracked by R-018.
- PR #151 added one branch-only observation n=167 after the 166-entry main prefix. The new clean handoff PR #152 preserves #151 as a second parent and records its tail in a reconciliation manifest, but keeps main's dm ledger/state as the canonical tree. No event is silently rewritten or adopted.
- Pentad workflow is changed to read-only verify and to permit a stateful tick only on main **after** a successful chain verification. With current TAMPERED base, verify must fail and tick must skip. This is intentional fail-closed behavior, not a CI defect.


### Root cause confirmed — Pentad R-018 / merge 5298bd1
- Historical parent ledgers were reconstructed from exact commits: local feature branch `cb3d864` had 33 records; `origin/main` `fc3e2e7` had 39; their common prefix was 31 records, so both diverged at sequence 32.
- Merge commit [`5298bd1`](https://github.com/rtynbirf/polimat-hub/commit/5298bd1cd9350437cfdac049a099a31bdc53af0a) explicitly reports conflicts in `dm/ledger.jsonl` and `dm/state.json`. Its resulting 41-record ledger matches the 39-record origin/main chain for 39 entries, then appends the 2-record feature tail (n=32, n=33). Current main preserves this 41-entry prefix.
- This is a branch-history merge error, not evidence of malicious modification. A linear hash chain was treated as if divergent branch tails could be concatenated. The first invalid physical entry is 40.
- Repair is not executed. The old ledger/state remain immutable evidence. Proposed repair must model both tails as parallel branches and require human review. The new Pentad workflow fails closed on invalid chain and skips tick.
- **Operational deadline:** main's existing scheduled Pentad tick is `49 21 * * 3` (next scheduled tick: 2026-12-23 21:49 UTC). The fail-closed workflow is only in draft PR #152 and is not active on main until reviewed/merged.


### Fail-closed CI result observed (PR #152, 2026-12-18)
- [Pentad PR verification #50386607248](https://github.com/rtynbirf/polimat-hub/actions/runs/50386607248) failed at the intended guard: `chain.ok=false`, `n=40`, `head=d469cf70344803be`, `flags=[TAMPERED]`.
- The stateful tick job was **SKIPPED**. [Smoke guard #50386607143](https://github.com/rtynbirf/polimat-hub/actions/runs/50386607143) and [domain automaton #50386601402](https://github.com/rtynbirf/polimat-hub/actions/runs/50386601402) passed.
- This proves the guard is active in PR #152; it does not change main. Main still has the old scheduled workflow until PR review/merge.
