# 07 — Карта орбит интеграции: кто что уже делает

**Статус:** OBSERVED README-level mapping + SYNTHESIS. Это карта ответственности и границ, не доказательство совместного runtime-вызова. Все ссылки ниже ведут на действующие органы; прямые адаптеры требуют проверки их локальных AGENTS, точных схем, тестов и refs.

## Архитектурный принцип

Не строить новый универсальный движок, который поглощает существующие органы. Собрать переходный протокол поверх них, сохраняя специализацию и их собственные реестры:

- **index** — SSOT каталога органов и refs; не дублировать.
- **karta** — производная карта; не делать вторым SSOT.
- **polimat-hub** — координация, архитектурные ADR, интеграционные тест-векторы и журнал решения.
- **GENESIS / GENESIS v0.5** — модель возникновения, изменения состояний, операторов и фиксированных точек.
- **LFS Core** — экспериментальная проверка целей, обязательств, пересмотра и отказа; не считать общим хранилищем знания.
- **Factum** — собственный FSM/heartbeat и append-only журнал измерений.
- **Lex Naturae** — проверяемость claim/evidence и артефактов в заданном scope.
- **Nemoy Svidetel** — DGF-NCG, findings, gates, detached statements, receipts, independent checker, reproducibility dossier и witness genealogy.
- **Invariant Manifest** — контракты/инварианты и контрпримеры; точный mapping к состояниям нового протокола ещё требует source-level проверки.
- **ST-CKG Core** — формальная проверка семантических мостов, включая доказанные потери и контрпримеры при отображении.
- **Cell Swarm** — автономность клеток, consent-before-exchange, pinned references и offline bootstrap.
- **Hologram** — распределённая целостность/восстановление частей; не доказательство истинности содержания.
- **Polymath Multiagent** — параллельное исполнение разных навыков и синтез кандидатов; не финальный арбитр.
- **Singulyar / USE** — человеческий интерфейс, тексты/языки, преобразование и выбор человека; место применения сквозного сценария.

## Наблюдаемые механизмы и границы

| Орган | Наблюдаемый механизм из README/кода, просмотренного в этой разведке | Граница, которую нельзя нарушить |
|---|---|---|
| `genesis-v05` | `lattice.py`, `meta_operator.py`, `reconcile.py`, `witness_v05.py`; capabilities несут тип/SHA/версию; `detect_emergent` исполняет родителей и ребёнка на контрольных состояниях | q-hat — оценка на траектории, не универсальная теорема; witness может разделять семантику движка |
| `lfs-core` | стенд A–E для реактивности, упорства, внешней цели, self-goal и пересмотра | ценность целей в аудите v0.6.1 не подтверждена; NOT_REFUTED ≠ доказано |
| `factum` | FSM `IDLE→RECON→IGNITE→MEASURE→RECORD→IDLE`; append-only `JOURNAL.md`, `--verify` | собственный журнал и его формат остаются у Factum; не переносить его события в новый журнал |
| `lex-naturae` | типы claim; artifact SHA-256, excerpt, CSV-cell measurement, units/ranges, scope и conflict checks | не доказывает истинность смысла, подлинность URL, факт проведения эксперимента или независимость источников |
| `nemoy-svidetel` | `Branch`, `Finding`, `DGFNCGEngine`, некомпенсируемые gates, `IndependentChecker`, `MutationLab`, QD archive, Behavioral Attestation, dossier round-trip, `WITNESS_LEDGER.jsonl` | receipt подтверждает регистрацию, не истину; SYNTHESIS_CANDIDATE не сертифицируется автоматически; его ledger — существующий владелец генеалогии |
| `polymath-stckg-core` | Lean 4 bridge theorems; явные LOSSLESS/LOSSY/NO NATURAL BRIDGE классы; counterexample-first | не предполагать, что отображение сохраняет смысл: каждый bridge требует доказательства или явного witness потери |
| `cell-swarm` | `swarm.json` pins; автономные клетки; согласие до обмена; fail-closed PeerManifest | связь по указателям и явному согласию; не встраивать несанкционированный импорт/вызов |
| `hologram` | Merkle fragments, Reed–Solomon recovery, проверка удалённых осколков | восстановление байтов/манифеста ≠ восстановление истины и семантического контекста |
| `polymath-multiagent` | asyncio parallel agents, уникальные навыки, synthesis/dedup | параллельность и дедуп не доказывают независимость, качество или полноту |
| `singulyar` | USE hierarchy; human-facing PWA; contracts for envelopes, object passport, representation, session event, witness | канон страницы и data/versions.json остаются источником её состояния; человек принимает смысловой выбор |

## Предлагаемая композиция без конкурирующих реестров

1. **Difference Engine (polimat-hub, pure validator):** проверяет форму перехода и классифицирует заявленные membrane gates. Не хранит события и не запускает чужие органы.
2. **GENESIS v0.5:** предлагает/исполняет оператор изменения и измеряет возникновение на заданных контрольных состояниях.
3. **Lex Naturae:** проверяет заявленные claims и артефакты в пределах доступных методов.
4. **ST-CKG:** проверяет формальные семантические мосты; потери отображения остаются явными.
5. **Nemoy:** производит независимый finding, detached statement, receipt, dossier и хранит genealogy в своём ledger.
6. **Factum:** предоставляет heartbeat/FSM факт о состоянии своего процесса; не превращается в универсального судью.
7. **Invariant Manifest + Cell Swarm:** задают инварианты, границы клетки и согласие на межорганный обмен.
8. **Hologram:** обеспечивает обнаружение повреждения/восстановление поддерживаемых артефактов.
9. **Polymath Multiagent:** исследует альтернативы параллельно; независимость каждого критика проверяется отдельно.
10. **Singulyar/USE:** показывает человеку исходник, преобразования, расхождения и основания; решение человека — отдельное событие.

## Следующий реальный вертикальный срез

**Один переход, один source artifact, один новый вопрос:**

1. Получить исходные байты/контекст/разрешение и привязать их к существующему объекту.
2. GENESIS v0.5 исполняет одну трансформацию на контролируемых состояниях; фиксируются оператор, версия, параметры, before/after.
3. Lex Naturae проверяет доступные claim/evidence ссылки и артефакты.
4. ST-CKG проверяет конкретный bridge; если bridge LOSSY/NO NATURAL BRIDGE, потеря не маскируется.
5. Nemoy получает только разрешённый пакет, формирует finding и сохраняет genealogy; независимый checker получает dossier без внутренних forced gates.
6. Difference Engine проверяет, что closure type, residue, scope и next-question/falsifier представлены; он не переписывает Nemoy ledger.
7. Cell Swarm/consent boundary контролирует обмен между репозиториями; Hologram проверяет восстановимость переданного пакета.
8. Singulyar показывает результат и альтернативы; человек выбирает или оставляет UNKNOWN.
9. Потомок/новый исполнитель восстанавливает ход только из экспортированного пакета и указанных refs.

### Критерии прохождения

- ни один существующий SSOT/ledger не скопирован;
- точные repo/ref/SHA, schema versions и evidence refs сохранены;
- факт, решение и зарегистрированный вопрос не смешаны;
- новый вопрос связан с residue и имеет falsifier;
- UNKNOWN остаётся UNKNOWN;
- независимый verifier может выдать FAIL/UNKNOWN, не наследуя скрытое состояние генератора;
- consent/authority и privacy проверяются отдельно;
- восстановление подтверждено на независимом клоне;
- человеческий выбор и его основания не имитируются агентом.

## Что пока UNKNOWN

- точная схема перехода, совместимая одновременно с GENESIS v0.5, Nemoy, Lex Naturae и ST-CKG;
- достаточная независимость между Nemoy's IndependentChecker и конкретными новыми verifier adapters;
- способ выразить human decision и QUESTION_REGISTERED в текущем формате Nemoy без потери семантики;
- политика retention/deletion при append-only genealogy;
- возможность round-trip восстановления именно смыслового контекста, а не только байтов/структуры.

До снятия этих UNKNOWN адаптеры не должны записывать в существующие production ledgers.

## Проверка CI и инвентарных источников (2026-12-13)

- Проверяемый PR head: `1a64a7def65986e7f41f73d76321b716297dec6d`.
- Workflow `СМОУК-СТРАЖ`, run `49045610583`: conclusion `action_required`; GitHub Jobs API вернул `total_count: 0`. Следовательно, workflow не дал исполняемого результата; PASS не заявляется. Требуется разрешение GitHub на запуск Actions для этого PR/ветки либо запуск доверенным workflow внутри репозитория.
- `meta-manifest.yml` датирован 2026-11-10 и содержит totals.repos=51. Это исторический снимок, не актуальная инвентаризация; его нельзя использовать как SSOT для заявленного текущего флота из 91 репозитория. До обновления источника реестра любые выводы о полноте охвата помечаются UNKNOWN.
- В списке файлов PR присутствуют также `dm/ledger.jsonl` и `dm/state.json`. Они требуют отдельной проверки происхождения и намеренности изменения перед merge; их нельзя автоматически считать частью GENESIS-LFS.
- Этот аудит подтверждает только состояние API и метаданных файлов на указанном SHA. Он не подтверждает runtime-вызов GENESIS → Lex Naturae → Nemoy.

## Executable vertical-slice harness (2026-12-13)

Added `execution/genesis-lex-nemoy/run_vertical_slice.py` and `.github/workflows/genesis-lex-nemoy.yml`.

The harness is designed to call the real upstream implementations at immutable refs:
- GENESIS v0.5: `081837d518c7fbcbc7974dcbfcfb2794c13fce50`
- Lex Naturae: `fe021d0c40494b75e134180c37afaa512b245813`
- Nemoy Svidetel: `7ffc1204cb056ff8e33f22c53f206eedbf5dbb1b`

Run sequence: GENESIS executes a controlled operator and verifies its native event chain; Lex Naturae checks a claim against the emitted artifact bytes and SHA-256 while deliberately retaining epistemic status UNKNOWN; Nemoy reconciles explicit parent/child branches carrying those exact artifact references, exports its native reproducibility dossier, and the IndependentChecker verifies detached statements. A separate Python process reloads the exported dossier and checks statement hashes, receipts and the expected dossier SHA-256. Trace outputs are configured as a CI artifact.

**Execution status:** GitHub created workflow runs `49046224737` (existing smoke guard) and `49046224937` (vertical slice), both with conclusion `action_required`. The Jobs API returned zero jobs for both runs. Therefore the harness has been committed to the PR but has **not yet executed** in GitHub Actions. No transition, Lex result, Nemoy finding, or recovery PASS is claimed until the workflow runs and its trace artifact is inspected.

**Scope warning:** This is a controlled synthetic vertical slice that exercises real pinned code paths; it is not yet a production data path, nor proof of semantic correctness, authority, independent source authenticity, or cross-device recovery. Lex remains UNKNOWN by design.

## House-law reconciliation — manifest gate remains open

The repository's live `AGENTS.md` requires new files to be registered in SPDX/REUSE.toml, MANIFEST/portability.json and the Cell Swarm genome in the same commit. A recursive Git Trees API inspection of the PR head found no `REUSE.toml`, no `portability.json`, and no `swarm.json` in this repository. The current `cell-swarm/swarm.json` was inspected separately and has no `polimat-hub` cell entry to update. The existing `meta-manifest.yml` is a historical repository inventory (51 repos, dated 2026-11-10), not a file manifest. Therefore the newly added files are **not yet fully reconciled with the house's manifest requirements**. I did not invent schemas, add a competing manifest, or modify the Cell Swarm genome without an existing cell contract. This is a merge blocker, not a PASS.

The house ritual v2.2 §1 and AGENTS.md product-completion law also require machine evidence on the current SHA, artifact cleanup, audit and runtime confirmation. Current workflow runs are `action_required` with zero jobs; these obligations remain open.
