# 15 — Срез сессии 2026-12-28 · Protohuman → SINGULYAR → GENESIS-V05

> Append-only handoff. Базовый пакет и срезы 00–14 не переписывались. Все PR ниже остаются открытыми, если прямо не указано MERGED.

## Сессия

- Дата/время UTC: 2026-12-28.
- Исполнитель: ChatGPT / Полимат.
- Scope / orbit: `rtynbirf/protochelovek` (V6 readiness); `rtynbirf/singulyar` (INIT-S-001, семья ЕДИНОЕ ОКНО); `rtynbirf/genesis-v05` (INIT-GEN-001, read-only gate/status audit); связанные SSOT `rtynbirf/index` и `rtynbirf/rtynbirf`.
- Базовый handoff commit: `polimat-hub/main@053bc2be243f023e492e26e2144d46b69bb32c93`.
- Live fleet count: 94 репозитория по owner listing; 0 archived; 0 forks. `index/projects.json` на main имел 92 записи; PR #29 доводит candidate SSOT до 94/94.
- Источники: GitHub connected repository/contents/compare/check-runs инструменты; срез 2026-12-28. Внешние сайты/API не использовались.

## Результаты

### Подтверждено

- [x] `protochelovek/main` HEAD `12fbc408a4035bf16c6dbf11606d0078ef11799e`; прочитаны README, AGENTS, протокол V6 v1.1, свод операций и независимая проверка X.3.4.
- [x] V6 readiness: 11 обязательных условий проверены по артефактам. Протокол и red-team verdict есть; preregistration, пилот, power calculation, опубликованная выборка, синтетически проверенный анализатор, фактическая межкодировочная согласованность, действующая матрица ослепления и независимые назначения не подтверждены.
- [x] `singulyar/rumu` HEAD `1edd1ccad31fbde654446f9ee254b5e63fb717b9`: 107 HTML/HTM; 53 door records; 52 local routes + 1 external; missing local routes = 0; 55 HTML вне локального реестра.
- [x] В `data/versions.json` существующая `СИНГУЛЯР_43_ЕДИНОЕ_ОКНО_КОММУНИКАЦИИ.html` зарегистрирована как ·55 ЕДИНОЕ ОКНО. Никакой новой двери ·43 не создаётся.
- [x] `cell-swarm/main`: `dm/state.json` сообщает `ОСТАНОВ`, `chain.ok=false`, `TAMPERED`, chain.n=26; `dm/ledger.jsonl` содержит записи до n=166. Не переписывать журнал, не менять pin и не обходить oracle.
- [x] `genesis-v05#315` MERGED; #291 non-mergeable (161 ahead / 32 behind); #306/#310/#311/#316 открыты и имеют перечисленные ниже ограничения.

### Изменено

1. **PROTOHUMAN:** [protochelovek#2](https://github.com/rtynbirf/protochelovek/pull/2), branch `agent/v6-readiness-audit`, HEAD `dbad0b385e91f547109cb7ac63cc3fe581c508b4`. Добавлен аудит 11 условий. PR open, mergeable=true; CodeQL, летопись-страж, FENS/gitleaks, zizmor и protocol-verify завершились action_required (runs 52292733205, 52292733673, 52292732889, 52292732934, 52292733615); PASS не заявляется. Вердикт: NOT READY — запуск запрещён.
2. **SINGULYAR:** [singulyar#294](https://github.com/rtynbirf/singulyar/pull/294), branch `docs/einnoe-okno-family-audit`, HEAD `4eedf3b9cfa516e0d62af761c0025bcbd7f0aa7c`. Добавлены три карточки для communication-map, legacy-proposal-43 и one-screen-mockup; обновлён индекс пилотной партии. Вместе с прежней карточкой EMERGENT prototype покрыто 4/55 вне-реестровых HTML. PR open, mergeable=true. После создания PR exact-HEAD CI: 6/7 workflows SUCCESS; sovereign oracle run 52292327406 FAILURE на сверке pin cell-swarm после 3×90s retries. Код/двери/контракты не менялись; PR не merge-ready.
3. **Account SSOT:** [index#29](https://github.com/rtynbirf/index/pull/29), branch `docs/register-new-active-bodies`, HEAD `79c6bd87ecaabdb681648261f4c4bec1a9db8fd5`. Добавлены активные `pid-integrity` и `protochelovek`; read-back 94/94, missing=0, extra=0. PR open, mergeable=true; workflows не обнаружены.
4. **Initiative journal:** [rtynbirf#48](https://github.com/rtynbirf/rtynbirf/pull/48), branch `docs/session-2026-12-28-continuation`, HEAD `165a0a20a472faa35e1266caf6be901fadc8a8bf`. Добавлены append-only записи Protohuman/SINGULYAR/GENESIS-V05 и SSOT. PR open, mergeable=true; CodeQL, летопись-страж, zizmor и protocol-verify завершились action_required на exact HEAD (runs 52292910424, 52292910919, 52292910237, 52292910921); PASS не заявляется.

### Проверки и блокеры

- [x] SINGULYAR #294: read-back всех четырёх файлов; PR diff содержит ровно 4 документа. Runtime не выполнялся.
- [x] SINGULYAR #292: manifest path fix `C:/...` на точном HEAD `8f2c988893a298c7335cb887819d2b9f141e8f53`; 6/7 workflow SUCCESS, sovereign oracle FAILURE из-за cell-swarm TAMPERED/ОСТАНОВ. PR не сливать до штатного восстановления зависимости.
- [x] GENESIS-V05 #306: AAPS/SINGULYAR integration, independent-witness, agent gate и watcher SUCCESS; capability completion FAILURE.
- [x] GENESIS-V05 #310: исправление проверки evidence против pinned baseline tree; #311: исправление ancestry для synthetic merge checkout. #311 PR gate заблокирован global freeze; не обходить.
- [x] GENESIS-V05 #316: watcher, independent-witness и agent gate SUCCESS; capability completion FAILURE на baseline/evidence behavior, ожидает штатного исправления checker.
- [x] GENESIS-V05 #291: 161 commits ahead / 32 behind main, mergeable=false. Не пытаться слить массивную ветку.
- [x] Производственная пауза «А ПОЧЕМУ?» остаётся ACTIVE. Никакие G0–G7, эпизоды, аудио/видео, QC, человеческие approvals или release state не менялись.

## Остаточные риски и UNKNOWN

- V6 P2 и группирующий индекс недостаточно операционализированы: не зафиксированы единица j, знаменатель базовой частоты, оценка условной вероятности, конкретная permutation null model, сохранение маргиналов, число перестановок/seed, нормировка избытка и пропуски. Кодирование до этого закрепит произвольную методику.
- Вне-реестровые 55 HTML не являются мёртвыми по факту отсутствия в `data/versions.json`. Для семьи ЕДИНОЕ ОКНО потребители вне `rumu` остаются UNKNOWN.
- Полный поиск всех 107 HTML, 496 JS и 354 JSON-файлов на ссылки в SINGULYAR не выполнен; точные пути проверены только в основных точках входа.
- SINGULYAR oracle зависит от целостности cell-swarm; текущий стоп нельзя обходить.
- GENESIS-V05 production pause и глобальный freeze не сняты; технические PR не считать принятыми только по CI.

## Решения владельца

Новых решений не запрашивалось. Человеческий sign-off, публикация, назначение независимых исследователей и ручная runtime-приёмка не имитировались.

## Продолжить отсюда

**Следующее конкретное действие:** закрыть методологическую неоднозначность V6 P2 и null-модели в отдельной предрегистрационной спецификации (без реальных данных), затем написать детерминированный анализатор и synthetic fixtures.

**Почему оно следующее:** это ближайшая техническая часть обязательного V6 readiness gate, которую можно сделать без запуска запрещённого пилота и без назначения внешних/независимых участников.

**Критерий готовности:** определения однозначны; алгоритм и параметры воспроизводимы; synthetic tests покрывают положительные, отрицательные, граничные и missing-data cases; ни один реальный проект не анализируется; запуск всё ещё запрещён до всех 11 условий.

**Что не повторять:** не перечитывать с нуля весь корпус; использовать текущие SHA и PR #2/#294/#29/#48. Не повторять поиск по index/projects.json — разница 94/92 уже доказана. Не менять cell-swarm ledger/pin и не обходить GENESIS global freeze.


### Correction after PR creation · polimat-hub own append-only observer

- PR [polimat-hub#159](https://github.com/rtynbirf/polimat-hub/pull/159) unexpectedly includes automated append-only changes to `dm/ledger.jsonl` (records 252–254) and a refreshed `dm/state.json`. These writes were made by the repository's observation automation after branch pushes, not by the documentation update.
- Live main at the same time: ledger 251 records; state `ОСТАНОВ/TAMPERED`, `chain.n=40` (valid prefix). The PR branch has 254 records; chain remains `TAMPERED`. This is the pre-existing R-018 integrity stop, not a recovery.
- PR #159 body was corrected to disclose the side effect and explicitly prohibit merge until R-018 and the append-only branch delta are independently reviewed. No ledger rewrite, force-push or recovery attempt was made.
