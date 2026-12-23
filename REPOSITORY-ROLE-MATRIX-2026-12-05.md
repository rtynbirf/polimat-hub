# Матрица 91 репозитория — роли и целевое положение
**Срез:** 2026-12-05 · **Источник инвентаризации:** GitHub API + recursive Git trees + README каждого репозитория · **Ветка:** `feat/account-organism-architecture-2026-12-05`

Статусы в таблице — архитектурная классификация, не оценка качества кода. `KEEP` означает сохранить орган в целевом организме; `DERIVED` — производное представление, править первоисточник; `POINTER` — указатель/совместимость; `FORK` — upstream fork; `ARCHIVED` — исторический архив; `SENTINEL` — намеренно пустой системный узел; `BOUNDARY REVIEW` — сначала проверить пересечение с соседями, не сливать автоматически.

| # | Репозиторий | Целевой домен | Каноническая ответственность | Целевое положение |
|---:|---|---|---|---|
| 1 | `cell65-host` | SYSTEM / browser autonomy | Сетевой узел, прокси и антицензорная инфраструктура | KEEP; дополнить контрактом к browser family |
| 2 | `singulyar` | RUVSON / живое применение Semantic Core | PWA/offline-first среда человеческого взаимодействия: произведения, языки, текст, синхрон, голос, поиск, представления и выбор | KEEP; не только consumer: двунаправленная живая среда Semantic Core; semantic service ↔ human interaction; provenance и consent обязательны |
| 3 | `singulyar-llm` | RUVSON / model | Локальная модель команд/голосового управления | KEEP; версионировать модель и inference contract |
| 4 | `polymath-os` | RUNTIME / substrate | Суверенная базовая среда и системные слои | KEEP; substrate, не аккаунтный монолит |
| 5 | `H-PE11-PHOENIX` | SYSTEM / Windows | WinPE, операционная сборка и память поставок | KEEP; отдельный Windows organ |
| 6 | `rtynbirf.github.io` | DELIVERY / web | Веб-витрина и PWA-плеер аккаунта | KEEP; только delivery, не источник контента |
| 7 | `global-video-platforms-registry` | KNOWLEDGE / registry | Проверяемый реестр видеоплатформ | KEEP; dataset + provenance |
| 8 | `voice-atlas-llm` | RUVSON / voice | Атлас/модельная линия голоса | KEEP; consent + model/data cards |
| 9 | `ruvson-lyrics` | RUVSON / corpus | Канонический источник письменных текстов и редакций | KEEP; source of truth для lyrics |
| 10 | `ruvson-rse2` | RUVSON / pipeline | Производственный конвейер одной песни/голоса | KEEP; отделить source corpus от derived audio |
| 11 | `karaoke-dream` | RUVSON / product | Самостоятельный браузерный karaoke-продукт/эксперимент | KEEP; потребляет корпус по контракту |
| 12 | `os-forge` | SYSTEM / build | Сборка ISO по наблюдаемой конфигурации среды | KEEP; reproducible build + source manifest |
| 13 | `nous` | GOVERNANCE / agent genesis | Конституция и генезис агентного исполнения | KEEP; границу с человеческой конституцией описать |
| 14 | `windows-chronicle` | KNOWLEDGE / canonical history | Каноническая историческая база Windows | KEEP; canonical source for Windows exposition |
| 15 | `repo-doctrine` | GOVERNANCE / repository policy | Нормы устройства, безопасности и жизненного цикла репо | KEEP; policy source, без копирования в книги |
| 16 | `github-runbook` | GOVERNANCE / operations | Практическое руководство по настройкам GitHub | KEEP; runbook, не закон/конституция |
| 17 | `commons` | RUNTIME / external integration | Сборка внешних open-source органов по consent/license/contracts | KEEP; интеграция внешних проектов, не дублировать cell-swarm |
| 18 | `domovoy-tweaker` | SYSTEM / Windows product | Управление Windows как состоянием с ledger/drift/undo | KEEP; отдельный исполняемый продукт |
| 19 | `polymath-atlas-v107` | FORMAL / legacy generation | Предыдущее поколение операционного атласа | LEGACY; сохранить оригинал/историю, не считать текущим каноном |
| 20 | `neutral-browser` | PRODUCT / browser | Отдельный браузерный движок/продукт | KEEP; самостоятельный lifecycle |
| 21 | `uace-pml` | PRODUCT / AI export | Основной экспортёр диалогов и PML-структура | KEEP; кандидат на canonical core UACE |
| 22 | `task-graph-propagator` | RUNTIME / graph engine | Универсальный пропагатор графа задач | KEEP; дать typed API и consumers |
| 23 | `rent-mechanism-q43` | RESEARCH / economics | Формальная исследовательская модель рентного механизма | KEEP; отдельная предметная модель |
| 24 | `red-thread-debt-audit` | RESEARCH / economics | Эмпирический аудит динамики суверенного долга | KEEP; источник эмпирических данных/результатов |
| 25 | `cell-swarm` | RUNTIME / swarm fabric | Геном роя, peer manifest, consent и bootstrap | KEEP; account-wide cell membership не подменять полным repo inventory |
| 26 | `polimat-task174` | VERIFICATION / protocol | Строковый протокол проверки канона и blind acceptance | KEEP; независимый verification method |
| 27 | `polymath-tools-atlas` | KNOWLEDGE / tools | Каталог AI-инструментов и CLI | KEEP; dataset, не executable runtime |
| 28 | `.github` | CONTROL PLANE / platform | Community defaults, reusable workflows, шаблоны и общие CI-механизмы | KEEP; общий технический слой |
| 29 | `agryp` | RUNTIME / supervisor | PID1-процессный супервизор агентов | KEEP; runtime component |
| 30 | `runtime-protocol` | RUNTIME / cell model | Исполняемая модель динамики клетки и фаз | KEEP; contract для клеток |
| 31 | `web-evolution-1991-2026` | EXPOSITION / web history | Автономная веб-экспозиция | KEEP; самостоятельный артефакт с источниками |
| 32 | `language-through-the-ages` | EXPOSITION / legacy edition | Предыдущая редакция темы языка, сохранённая как исторический оригинал | LEGACY; не удалять, ссылки и provenance сохранить |
| 33 | `universal-agent` | RUNTIME / historical | Исторический универсальный агент | UNARCHIVED 2026-12-15 (решение владельца): история сохранена; мозг с 0.6.0 слит в `polymath-multiagent/universal`; тело восстановлено во флоте (Actions включены, CI зелёный, канон-блок в AGENTS.md) |
| 34 | `edinyy-svod` | GOVERNANCE / human constitution | Конституция Хозяина и процедура изменения канона | KEEP; human-owned constitutional source |
| 35 | `release-vault` | CONTROL PLANE / release storage | Шифрованное хранение релизных ассетов | KEEP; не заменяет Git mirror |
| 36 | `cell-rs` | RUNTIME / Rust primitive | Rust-клетка для reconcile/hash-chain | KEEP; общий контракт с runtime-protocol через тест-векторы |
| 37 | `markitdown` | TOOLING / document ingestion | Fork Microsoft MarkItDown для преобразования документов | FORK; upstream/local delta/license раздельно |
| 38 | `polimat-hub` | CONTROL PLANE / architecture | Архитектурные решения, аудит, журнал реструктуризации и пломбы | KEEP; архитектурный штаб, не SSOT инвентаря |
| 39 | `rumu` | RUVSON / compatibility | Имя/указатель на тело, живущее в ветке singulyar | POINTER; сохранить pin и тест целостности |
| 40 | `rtynbirf` | CONTROL PLANE / account face | Профиль аккаунта, входные маршруты и аккаунтные инструкции | KEEP; account-facing root |
| 41 | `polymath-gen` | RUNTIME / media agent | Агент генерации изображений/видео с критикой | KEEP; отдельный agent capability |
| 42 | `revo` | TOOLING / layout renderer | Layout → render → critique → revise | KEEP; общий renderer/метод, не путать с баннерным оформлением |
| 43 | `polymath-stckg-core` | FORMAL / knowledge graph | Проверяемый мост ST-CKG к Lean core | KEEP; explicit loss map |
| 44 | `uace-polymat` | PRODUCT / browser tools | Userscripts и Cookie Vault bundle | BOUNDARY REVIEW с uace-pml; разделить core, packaging и products |
| 45 | `combain-v2` | PRODUCT / messaging | Self-hosted messenger | KEEP; независимый продукт |
| 46 | `polymath-atlas` | FORMAL / legacy generation | Предыдущее поколение атласа перед Gestalt canon | LEGACY; сохранить оригинал и связь SUPERSEDED_BY |
| 47 | `domovenok` | PRODUCT / home app | Командный центр задач/комнат/расходов дома | KEEP; продуктовый слой |
| 48 | `polymat-hive` | RUNTIME / agent crew | Экипаж агентов на GitHub Actions | KEEP; orchestration pattern, границу с polymath-multiagent описать |
| 49 | `polymath-multiagent` | RUNTIME / orchestration + semantic core | Мультиагентная оркестрация и интеграционный контур USE | KEEP; основной интегратор семантического устройства |
| 50 | `POLYMATH-ATLAS-GESTALT-CANON` | FORMAL / Lean canon | Машинно-доказанный Gestalt/knowledge graph canon | KEEP; canonical Lean source |
| 51 | `yazyk-skvoz-epohi` | EXPOSITION / canonical language | Каноническая финальная редакция v21, зафиксированная книгой ekspozicii | KEEP; canonical edition; supersedes language-through-the-ages |
| 52 | `domovoy-ritual` | GOVERNANCE / agent lifecycle | Исполняемый FSM рабочего такта агента | KEEP; общая процедура, не account health |
| 53 | `linguistic-code` | EXPOSITION / language experience | Интерактивный философский артефакт о языке/теле/опыте | KEEP; самостоятельный продукт |
| 54 | `khozyain` | CONTROL PLANE / account FSM | Состояние и терминальные инварианты всего аккаунта | KEEP; account health/lifecycle authority |
| 55 | `github-doctrine` | DERIVED / documentation book | Снимки repo-doctrine и github-runbook | DERIVED; read-only, source refs + generator |
| 56 | `ekonomika` | DERIVED / research book | Снимки red-thread-debt-audit и rent-mechanism-q43 | DERIVED; read-only |
| 57 | `uace` | DERIVED / product book | Снимки uace-pml и uace-polymat | DERIVED; read-only; two source modules retained |
| 58 | `lean-canon` | DERIVED / formal book | Снимки POLYMATH-ATLAS-GESTALT-CANON и polymath-stckg-core | DERIVED; read-only; earlier atlas generations remain historical |
| 59 | `domovoy` | DERIVED / home book | Снимки шести органов Домового | DERIVED; read-only |
| 60 | `ekspozicii` | DERIVED / exposition book | Снимки шести текущих экспозиций и historical previous language edition | DERIVED; read-only; yazyk-skvoz-epohi v21 is canonical |
| 61 | `ruvson` | DERIVED / RUVSON book | Снимки песенной вселенной и смежных органов | DERIVED; read-only; edits only in source organs |
| 62 | `polymath-core` | DERIVED / POLYMATH book | Книга общих органов POLYMATH; README currently lists only polymath-gen | DERIVED; coverage UNKNOWN pending generator/tree audit |
| 63 | `index` | CONTROL PLANE / SSOT | Машиночитаемый реестр проектов, refs и статусов | KEEP; schema owner for repo descriptors |
| 64 | `free-man` | PRODUCT / browser privacy | Локальная блокировка трекеров/рекламы | KEEP; complements cell65-host |
| 65 | `hologram` | CONTROL PLANE / integrity | Merkle/erasure-coded verification of account snapshot | KEEP; integrity only, not semantic truth |
| 66 | `door-zero` | CONTROL PLANE / sentinel | Намеренно пустая граница системы | SENTINEL; не заполнять и не удалять автоматически |
| 67 | `singulyar-a0-audit` | VERIFICATION / independent audit | Независимые аудит-пакеты и mutation tests | KEEP; auditor evidence, not primary implementation |
| 68 | `fond-host` | RUVSON / distribution infra | CORS-хост для аудио-фонда | KEEP; delivery organ |
| 69 | `lex-naturae` | VERIFICATION / evidence schema | Машинно-проверяемый claim/evidence ledger | KEEP; canonical verifier/schema |
| 70 | `karta` | CONTROL PLANE / topology | Вычисляемая карта всех репозиториев и связей | KEEP; topology projection from SSOT + GitHub |
| 71 | `kb` | CONTROL PLANE / knowledge | Канонические знания, гайды и досье | KEEP; source links and provenance required |
| 72 | `code` | CONTROL PLANE / reusable code | Проверенные скрипты и snippets | KEEP; only reusable code, no competing source |
| 73 | `invariant-manifest` | VERIFICATION / invariants | Манифест инвариантов и falsifiable generation rules | KEEP; preserve conditional/contested verdicts |
| 74 | `lfs-core` | VERIFICATION / autonomy experiments | Стенд проверки целей, commitment и пересмотра | KEEP; experimental evidence line |
| 75 | `repo-seed` | CONTROL PLANE / bootstrap | Шаблон рождения нового репозитория | KEEP; golden path for new organs |
| 76 | `assembly-protocol` | VERIFICATION / assembly | Исполняемый протокол сборки и независимой приёмки | KEEP; reusable workflow candidate |
| 77 | `dogovor` | GOVERNANCE / agent contract | Соглашение агентов и проверяемые карточки правил | KEEP; subordinate to human constitution |
| 78 | `relomat` | VERIFICATION / relation typing | Типизированный автомат отношений | KEEP; shared relation vocabulary for atlas/index |
| 79 | `global-practice-atlas` | KNOWLEDGE / practices | Каталог глобальных практик и технологий | KEEP; source dataset |
| 80 | `inv-automat` | CONTROL PLANE / inventory FSM | Автомат живой инвентаризации и claims reconciliation | KEEP; feeds index/karta |
| 81 | `meta-layer-kit` | CONTROL PLANE / bootstrap package | Переносимый комплект мета-инструментов | KEEP; package, not second SSOT |
| 82 | `factum` | RUNTIME / evidence generation | Генерация наблюдаемых фактов и pulse ledger | KEEP; fact production, not final truth |
| 83 | `noosetka` | CONTROL PLANE / health dashboard | Сводное наблюдаемое состояние органов/миров | KEEP; projection of health contracts |
| 84 | `meta` | CONTROL PLANE / public metadata | Публичный API snapshot/map | KEEP; subset of index/karta, not duplicate SSOT |
| 85 | `nemoy-svidetel` | CONTROL PLANE / genealogy | Append-only witness genealogy and independent chain checks | KEEP; provenance witness, not truth authority |
| 86 | `genesis-v05` | RUNTIME / research | Operator Genesis, lattice and fixed-point experiments | KEEP; experimental line with explicit scope |
| 87 | `lex-domus` | VERIFICATION / account claims | Account-wide claims ledger and FSM | KEEP; consumes lex-naturae contract |
| 88 | `disciplina-myshleniya` | SEMANTIC CORE / human reasoning | Исполняемая дисциплина мышления и PID0/PID1 basis | KEEP; semantic/human foundation |
| 89 | `mirror-vault` | CONTROL PLANE / disaster recovery | Полное зеркало Git repositories и восстановление | KEEP; distinct from release-vault |
| 90 | `svobodny-dom` | PRODUCT / browser suite | Integrated browser-autonomy package | DERIVED PRODUCT; dependencies/pins to free-man + other organs |
| 91 | `phoenix-engine` | CONTROL PLANE / visualization | Живой атлас-граф/временная карта Универсума | KEEP; visual projection, not source of truth |

## Внешние разрешённые орбиты инициатив (не входят в инвентарь 91 репозитория)

Эти репозитории не принадлежат аккаунту `rtynbirf` и не включаются в счётчик 91. Они перечисляются отдельно только для фиксации явно разрешённой межрепозиторной ответственности.

| Репозиторий | Инициатива | Домен | Каноническая ответственность | Граница |
|---|---|---|---|---|
| `genesis-engine-project/genesis` | `INIT-GEN-001` | RUNTIME / reliability engineering | Самостоятельная инженерная орбита: durable DAG execution, retry authorization/fencing, side-effect intent/reconciliation, supervised continuation и recovery | AUTHORIZED владельцем 2026-12-23; не создаёт второй продуктовый контур, pipeline или SSOT; интеграция в `rtynbirf/genesis-v05` — через проверяемые интерфейсы и штатный review |

## Проверки полноты этой матрицы

- GitHub inventory: 91 repositories.
- Матрица: 91 unique repository names.
- Active/archived: 91 active + 0 archived (`universal-agent` распакован решением владельца 2026-12-15, evidence: polimat-hub slice 11, R-021).
- Fork: `markitdown` (fork status is independent of active/archived).
- Known derived books: `github-doctrine`, `ekonomika`, `uace`, `lean-canon`, `domovoy`, `ekspozicii`, `ruvson`, `polymath-core`.
- Explicit boundary reviews: `uace-pml` ↔ `uace-polymat` (two modules, exact ownership/overlap); `polymath-multiagent` ↔ `polymat-hive`; `free-man` ↔ `cell65-host` ↔ `svobodny-dom`. Documented lineage: `language-through-the-ages` → `yazyk-skvoz-epohi` v21; `polymath-atlas`/v107 → Gestalt canon; both previous generations retained.

**Матрица — первичная роль и целевое положение, а не доказательство всех технических связей.** Следующий этап для каждого BOUNDARY REVIEW — открыть исходники/контракты/потребителей, установить typed relation с evidence или оставить UNKNOWN.
