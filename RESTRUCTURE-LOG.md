# RESTRUCTURE-LOG · журнал операций ПОЛИМАТА

Формат каждой записи: **UTC-дата · операция · объект · машинное свидетельство · пломба**.
Принцип: запись появляется ДО деструктивной операции, свидетельство — после.

## 2026-11-08 · Мандат Хозяина

- Источник полномочий: чат-сессия 2026-11-08, токен предоставлен Хозяином в открытом виде.
- Границы: read/write по всем репозиториям аккаунта; создание, слияние, удаление — разрешены; содержимое чужих upstream-проектов не модифицируется.

## 2026-11-08 · Снимок-сверка ДО реструктуризации

- Операция: полный снимок API `/user/repos` → `audit/inventory-2026-11-08.json`.
- Свидетельство: 40 репозиториев-источников (24 публичных, 16 приватных), аккаунт создан 2022-12-01.
- Аудит содержимого: метаданные, языки, коммиты, контрибьюторы, README всех 40 — пройдены, вердикты в чат-отчёте Хозяину.

## 2026-11-08 · CREATE polimat-vault

- Операция: создано приватное хранилище пломб `rtynbirf/polimat-vault`.
- Содержимое: 4 git-бандла (rumu, windows-chronicle, windows-encyclopedia, windows-full-report) + `MANIFEST.sha256`.
- Свидетельство: API-ответ `full_name: rtynbirf/polimat-vault, private: true`; push main — успешен.

## 2026-11-08 · MERGE windows-трилогии

- Операция: тела `windows-encyclopedia` и `windows-full-report` перенесены в `windows-chronicle`
  каталогами `merged-from/windows-encyclopedia/` и `merged-from/windows-full-report/` + файл происхождения `MERGED.md`.
- Пломбы: исходные истории — `polimat-vault/bundle-windows-*.bundle`, SHA256 в `MANIFEST.sha256`.
- Статус: см. финальную секцию этого журнала (обновляется после сверки).

## 2026-11-08 · ABSORB rumu

- Операция: репозиторий-носитель имени `rumu` (самоописание: «честная заглушка»; код живёт веткой `rumu` в `singulyar`).
- Пломба: `polimat-vault/bundle-rumu.bundle`.
- Статус: см. финальную секцию.

## 2026-11-08 · DELETE по канону

- Операция: удаление `windows-encyclopedia`, `windows-full-report`, `rumu` после пломб и слияния.
- Предохранитель: у владельца GitHub — восстановление репозитория в течение 90 дней (Settings → Deleted repositories); полные зеркала — в `polimat-vault`.
- Статус: см. финальную секцию.

---

## ФИНАЛЬНАЯ СВЕРКА 2026-11-08 (после операций)

- DELETE `rumu`: HTTP 204, удалено.
- DELETE `windows-encyclopedia`: HTTP 204, удалено.
- DELETE `windows-full-report`: HTTP 204, удалено.
- MERGE: `windows-chronicle` ← 37 файлов (encyclopedia) + 29 файлов (full-report) в `merged-from/`, + `MERGED.md`; коммит fix после первой ошибки tar (пустые каталоги отловлены сверкой tracked-файлов).
- Снимок ПОСЛЕ: `audit/inventory-2026-11-08-after.json` — 39 репозиториев (40 − 3 удалённых + 2 созданных).
- `verify_architecture.py`: **ВЕРДИКТ — СОГЛАСОВАНА**, fails=0, warns=2 (ruvson-lyrics 514 МБ — сгенерированный билд КУБ-2026, singulyar 1541 МБ — медиа/контент караоке в git-дереве; это дорожная карта, не блокер).
- Кластеры: A=8, B=6, C=7, D=8, E=1, F=3, G=6.

## Дорожная карта (следующим заходам)

1. Билд КУБ-2026 (5×89,3 МБ, НЕ медиа — HTML+base64) из git-дерева → Releases/asset; деревья похудеют до <500 МБ (правило 4).
2. `edinyy-svod` перегенерировать по факту 39 репозиториев (сейчас в нём 37).
3. Ежеквартальный прогон `verify_architecture.py` с новой описью.
4. Токен, использованный в мандате, отзвать Хозяином после сессии (правило 7).

---

## РАУНД 3 · 2026-11-08 · Ревизия Хозяина и правки

1. **Токен**: греп реального токена по всем деревьям и всей истории трёх затронутых репо — 0 вхождений (38 ревизий). Единственный `ghp_` — плейсхолдер в README, заменён на `***`.
2. **rumu восстановлен** из пломбы `vault/bundle-rumu.bundle`: репо пересоздано, история и ветки возвращены push'ем бандла.
3. **Офлайн-копия**: `polimat-vault-offline-2026-11-08.zip` (90 файлов, бандлы+пак) отдана Хозяину вне GitHub.
4. **Настоящее слияние трилогии**: diff по sha256 деревьев → 19 уникальных файлов encyclopedia (таймлайн эпох) + 11 full-report (CSV, методология) влиты в натуральные пути; 7 полных дублей отброшены; 4 конфликта (guardian-tripwire.yml, AGENTS.md, PULSE.md, README.md) — канон приоритетен, чужие версии в `diffs/`. Слепая копия `merged-from/` удалена. Итог: 76 файлов.
5. **Независимая проверка guard'а**: боевой тест на расходном репо — force-push отклонён живым GH013 «Cannot force-push to this branch», remote не изменился, стенд удалён. singulyar: гейт С128 — надмножество polimat-guard, конфликта нет.
6. **Билд, не медиа** (поправка по замечанию Хозяина: «там только тексты» — по содержанию он прав): `ruvson-lyrics` — 5 частей RUVSON_QUANTUM_v5 (4×89 342 035 + 89 342 039 B = 446,7 МБ, 82,9% веса репо) в `download/konveyer/v5_parts/` — это ОДНО одностраничное HTML-приложение «КУБ-2026 · Квантовая Сансара v3» (HTML+JS+встроенный base64-пейлоад), разрезанное на 5 томов; аудиофайлов внутри дерева нет. Части перенесены в Release `media-vault`, источники верифицированы git-sha1 (part1/part5 перепроверены локально 2026-11-08 после ревокации токена: cda1c72e…, 11da60f5… — совпали; протокол `audit/media-migration-ruvson-lyrics.json` не сохранён, состояние релиза Хозяину видно в браузере: черновик-релиз виден только залогиненному владельцу). Дерево не переписано: полный сброс — git filter-repo + force-push, только по команде Хозяина (у агентов живые клоны). singulyar: 1156 МБ = тысячи мелких файлов, релизами не лечится — только rewrite истории.
7. **Консолидация**: `polimat-vault` свёрнут в каталог `vault/` внутри `polimat-hub`, отдельный репо удалён. 39 → 38 репозиториев.

## 2026-11-08 · ПАК ДОКУМЕНТОВ v2.1 · приёмка Хозяином на живой машине

- **v1 отозван как брак** (по замечанию Хозяина): имена файлов в ZIP — кириллица в UTF-8 без флага EFS (bit 11) → Проводник RU-Windows показывал CP866-кракозябры; батников не было вовсе. Виноват сборщик, не Windows Хозяина.
- **v2.1**: все 18 имён в архиве — чистая ASCII (транслит, карта имён в README); README — UTF-8 с BOM; батники (`START_HERE.bat`, `bat/1_verify_pack.bat` — certutil SHA-256 без Python, `bat/2_scan_tokens.bat` + `bat/scan_tokens.ps1` — PowerShell, полный шаблон токена) — чистый ASCII+CRLF, независимы от CP866/CP1251/65001; `SHA256SUMS.txt` — манифест на 17 файлов. v2.0→v2.1 — фикс строки RESULT (потерянные `!` в delayed expansion).
- **Приёмка на машине Хозяина** (C:\Users\6orman, 2026-11-08): пункт [1] — `OK=17 FAIL=0`, манифест сошёлся; пункт [2] — `Files scanned: 15, Real tokens found: 0, PASS`; README отрендерился кириллицей без искажений. Независимая проверка на целевой платформе — сильнейший вид верификации, фиксирую как пломбу.
- **Расположение**: копия пака — `docpack/` (18 файлов, ~93 КБ). Коммит локальный, push — после выдачи нового токена (старый отозван Хозяином).
- **Известная косметика v2.1**: баннер меню START_HERE.bat говорит «PACK v2», title — «v2.1». Правится в следующей содержательной пересборке (косметика — последней, по порядку Хозяина).

## 2026-11-08 · РАУНД 4 · подготовка к пушу без токена

1. **Ветка rumu восстановлена локально**: `mirror-rumu.git` содержит `membrane-2026-11-05`
   (0bbd068f) — refs зеркала байт-в-байт совпадают с `git bundle list-heads vault/bundle-rumu.bundle`
   (main 1a7d025, membrane 0bbd068, pull/1 0bbd068, pull/2 da84e31). На GitHub ветки нет
   (только main) — восстановление = одна команда push при первом токене.
2. **Дефект журнала устранён**: реконструирован `audit/media-migration-ruvson-lyrics.json`
   (в РАУНДЕ 3 протокол не сохранился). Все 5 sha1 частей RUVSON_QUANTUM_v5; part1/part5
   перепроверены локально (git-blob sha1 совпал, снят sha256); part2-4 — уровень
   «recorded» (зеркало ruvson-lyrics не пережило рецикл песочницы), поднять до
   «re-verified» при живом токене. Открытые пункты внутри JSON.
3. **Канон синхронизирован (ADR-011)**: rumu → кластер C, polimat-vault → FORBIDDEN.
   Прогон `verify_architecture.py` против after-описи: НЕ СОГЛАСОВАНА fails=1 —
   ожидаемо (опись старше консолидации vault→hub); снимок `audit/verify-2026-11-08-r4.txt`.
   Базовый прогон со старым каноном: СОГЛАСОВАНА fails=0 warns=2 (в РАУНДЕ 3).
4. **Очередь пуша** (одним заходом при первом токене, `scripts/push_queue.sh`):
   ① polimat-hub main: 5544911→ab3840c→3778bdf→<раунд 4>; ② rumu: membrane-2026-11-05.
   После пуша: свежая опись 38 репо через API → пргон верификатора → журнал.

## 2026-11-08 · РАУНД 5 · пуш и живые проверки (токен Хозяина)

1. **Пуш polimat-hub:main**: `ab3840c..81f749f` — docpack v2.1, РАУНД 4, inventory-суффикс,
   gitignore. Токен только в env, credential.helper из env; в URL/файлах/логах не появился.
2. **Ветка rumu membrane-2026-11-05 уже на GitHub** (0bbd068f, «Everything up-to-date»):
   совпадает с пломбой бандла. Открытый пункт РАУНДА 3 закрыт — ветку восстанавливать
   не пришлось (предыдущая сессия отметила «только main» — впечатления той сессии
   оказались неверны, живой API — истина).
3. **hub/vault НЕ пустые** (похороны тезиса чужого агента «size 0»): живой API —
   polimat-hub 690 КБ, /vault = 4 бандла + RLHF_DOSSIER_PACK_v2.zip + MANIFEST.sha256,
   байтовые размеры совпадают с локальными.
4. **Опись после пуша**: 41 репо (UTC 2026-11-07; песочница живёт по UTC).
   Новые вне канона: polymath-gen, rtynbirf → ADR-012 (ПРЕДЛОЖЕН). Верификатор:
   СОГЛАСОВАНА fails=0 warns=3. `audit/inventory-2026-11-07-post-push.json`.
5. **КУБ-2026 · 5/5 sha1 MATCH**: все ассеты релиза media-vault сверены git-blob sha1
   потоком (независимый канал — GitHub, не старое зеркало). Релиз опубликован
   (draft=false), не черновик. `audit/media-migration-ruvson-lyrics.json` обновлён.
6. **Открыто**: пустые релизы v4/v5 (0 ассетов — заполнить/удалить?); edinyy-svod
   (41 репо, генератор не найден); filter-repo ruvson-lyrics — только по команде Хозяина.

## 2026-11-08 · РАУНД 6 · fetchkit: инцидент доставки и починка (токен Хозяина)

1. **Инцидент**: FETCH_MODELS.bat выдан Хозяину БЕЗ tools/fetch_models.py →
   `[FAIL] tools\fetch_models.py not found next to this bat` на живой машине.
   Вина доставки (сборщика), не машины и не Хозяина. Свободный батник отозван.
2. **Фикс**: самодостаточный `POLIMAT_FETCH_KIT_V1.zip` — 4 файла (bat + tools +
   README + SHA256SUMS), источник истины `hub/fetchkit/`, сборщик
   `scripts/build_fetch_kit.py`. Стандарты пака v2.1: bat ASCII+CRLF, README
   UTF-8 BOM+CRLF, манифест ASCII+LF (sha256sum-совместим, не самохэшируется),
   round-trip ZIP байт-в-байт.
3. **fetch_models.py v2 — pin ревизий HF**: первый прогон фиксирует sha каждого
   репо в MANIFEST.sha256 (строки `# revision <repo> <sha>`), повторные прогоны
   докачивают строго ту же ревизию; `--pin SHA` — явно. Закрыт чек 09_PRIEMKA
   «Pin ревизий: не main» (был открыт: R4/Ф4).
4. **Замер весов по живому API HF** (докпаковская оценка «~650 МБ» была до замера):
   *_quantized-набор целиком = mt 1747 МБ + whisper-tiny 100 МБ. Плеер
   (index.html: `pipeline(..., dtype:"q8")`) реально грузит только
   encoder_model_quantized + decoder_model_merged_quantized → фильтр `minimal()`:
   mt 854 МБ + whisper-tiny 41 МБ ≈ 0.9 ГБ. Оценку «~650 МБ» в докпаке править
   при следующей содержательной пересборке пака (косметика, пак v2.1 не трогать).
5. **Живой тест в песочнице**: asr-tiny скачан целиком (13 файлов, 43.2 МБ,
   ревизия ff4177021cc4); повторный прогон — 0 докачек, ревизия та же;
   mt — список 9 файлов по ревизии 261c31d1a573 (encoder + merged + 7 конфигов).
6. **Приёмка fetchkit Хозяином на живой машине** (py -3): mt 9 файлов
   @261c31d1a573 + asr-tiny 13 файлов @ff4177021cc4 = 22 файла,
   `RESULT: OK`, манифест с ревизиями записан. Ревизии совпали с песочницей —
   копии Хозяина и песочницы взаимно согласованы (одна ревизия → одинаковые
   sha256, torrent-совместимы). Пломба — транскрипт приёмки 2026-11-08.
   Примечание: models\ плеер ждёт рядом со своим index.html
   (`localModelPath = ./models/`, allowRemoteModels=false); singulyar — так же.

## 2026-11-08 · РАУНД 7 · полная ревизия аккаунта и дорожная карта для роя (токен Хозяина)

1. **Опись `-audit`**: 41 репо (26 публичных, 15 приватных, 1 форк). Верификатор:
   СОГЛАСОВАНА fails=0 warns=3 (singulyar ~1547 МБ, ruvson-lyrics ~514 МБ — план Ф2;
   polymath-gen, rtynbirf вне канона — ADR-012). `audit/inventory-2026-11-08-audit.json`.
2. **Живые проверки**: релизы ruvson-lyrics — quantum-v4 и quantum-v5 ПУСТЫЕ (0 ассетов),
   media-vault 5/5; rumu main сдвинулся параллельным агентом: 1a7d025 → 53e1fa1
   («RTYNBIRF LABS cover») — пломба бандла старше live; membrane-ветка на месте (0bbd068).
3. **SWARM-ROADMAP.md v2.0** (корень hub): протокол входа агента, состояние, нумерованный
   реестр 41 репо «сделано/недоделано», приоритеты P0–P3 (тяжёлое раньше косметики).
   Заменяет docpack/02_ROADMAP.md как живой документ (сам пак не тронут — пломба приёмки).
4. **tools/ пополнены**: post_push_checks.py, verify_release_assets.py переехали из
   песочницы в репо (ADR-012 ссылался на них, а файлов в репо не было).
5. **Открыто (P0)**: filter-repo ruvson-lyrics (по прямой команде), ADR-005 singulyar,
   ADR-012 решение, пломбы после-слияния windows-chronicle и после-53e1fa1 rumu.
   Полный список с приоритетами — SWARM-ROADMAP.md §4.
6. **Параллельный внешний аудитор** (rtynbirf-labs, коммит ec5891e, только добавления):
   `AUDIT-2026-11-08.md` (инвентарь 41 с CI-состоянием и обложками LABS) + `ROADMAP.md`
   (волны 0–3, роли A0–A6, протокол приёма задач) + машинный слепок `audit/…external.json`.
   Аудиты взаимодополняющие, числа совпали (41 = 26 pub + 15 priv). Разграничение:
   их ROADMAP.md — план-приказ волн и приём задач; SWARM-ROADMAP.md — протокол входа
   агента, реестр «сделано/недоделано», приоритеты P0–P3; docpack/02_ROADMAP.md —
   пломба фаз Ф0–Ф6. Перекрытия: их W1-4/W1-5 = мои P0-1/P0-2, их W1-2 ≈ мой P1-7
   (edinyy-svod), их W2-6 = мой P3-16. Агентам: брать задачу в ОДНОМ файле и отмечать
   «taken by» по протоколу ROADMAP.md. Канонизация единого файла-приказа — Хозяин.
7. **Инцидент гонки в общей песочнице**: во время раунда 7 второй агент сменил режимы
   644→755 на 43 файлах hub (байты идентичны: 0 вставок, 0 удалений). Режимы откачены
   (`git checkout -- .`), содержание не пострадало. Первый push отбился
   (non-fast-forward, поверх ec5891e), перебазирован без потерь. Агентам: перед пушем
   fetch + rebase; режимы файлов не трогать; чужие незакоммиченные изменения — не коммитить.

## 2026-11-08 · РАУНД 8 · предложения по каждому пункту дорожных карт, сверка с мировыми трендами (токен Хозяина)

1. **Мандат**: «изучить дорожную карту, не упуская ни единого пункта; сравнить в вебе с
   лучшими мировыми трендами и практиками; завести на репо предложения по каждому пункту —
   свои, эмерджентные, сингулярные, уникальные, универсальные».
2. **Протокол входа исполнен**: опись `inventory-2026-11-08-predlozheniya.json` (41 репо),
   верификатор СОГЛАСОВАНА fails=0 warns=3 (известные: ADR-012 ×2, вес singulyar/ruvson-lyrics).
3. **PROPOSALS-2026-11-08.md** (корень hub, 499 строк): предложения по КАЖДОМУ пункту всех
   ТРЁХ карт — SWARM-ROADMAP (протокол 6 + P0–P3 19 + критерии), ROADMAP.md (правила 4 +
   волны W0–W3 25 + приём волны 4), ROADMAP-2026-11-08 (контракт 6 + W-AUD-01..16 + памятка 5).
   Матрица покрытия: 89/89 пунктов. Классы предложений: [Э] эмерджентное, [С] сингулярное,
   [У] универсальное, [О] обычное надёжное. 34 источника, все открыты 2026-11-08.
4. **Ключевые мировые находки**: (а) у REST есть эндпоинт Update code scanning default setup —
   гипотеза аудита «CodeQL API закрыт 404» устарела, пункт может закрыться без UI;
   (б) GitHub завёл Agents API (REST agent tasks: list/start/get + чейнджлог 2026-05) —
   волновые карты можно превращать в исполняемые задачи роя нативно;
   (в) SWH bulk-эндпоинт /api/1/origin/save/bulk/ — офсайт №3 пакетно;
   (г) coturn ~$20/мес (дешевле облака 70–90%), nostr-релей серверлес на Workers (75–90% дешевле) —
  экономика для ADR-010; (д) WebGPU + Transformers.js 3–20× и кэш моделей по-origin →
   «персист-кнопка» (navigator.storage.persist) — модели не выселятся из кэша;
   (е) флейки — карантин, не ретрай; (ж) Dependabot groups+cooldown.
5. **Собственные паттерны роя** (предложены впервые): «три сундука» + fetch_media.py
   (обобщение fetchkit на любые медиа), «тройной шлюз rewrite» (пломба→rewrite+fsck→тикет
   GC + график размера), «пломба-мембрана» (SHA в имени бандла), «карта = функция описи»
   (build_reestr/build_svod — обновлять руками отмирает), «критерии = скрипты»
   (criteria_check.py), «agent_checkin.py» (один командный вход агента), «носитель↔тело»
   (carrier_check.py — ноу-хау rumu/singulyar), «печка-тест» токена (401 как свидетельство),
   «супервизор тестирует себя» (смок agryp в CI), «минута-26» (шпаргалка соцпревью).
6. **Инцидент коллизии имён**: параллельный rtynbirf-labs в e62905d завёл свой
   PROPOSALS-2026-11-08.md (25/25 + 2 протокола) — ff-merge абортировся
   (untracked-файл с тем же именем), коммит ушёл поверх 9de8f15 без e62905d.
   Решение аддитивное: свой файл переименован в POLIMAT-PROPOSALS-2026-11-08.md,
   соседский сохранён как есть, перекрёстная ссылка в обоих смыслах добавлена
   в шапку своего. Урок: перед созданием нового корневого файла — fetch + проверка
   имени среди свежих коммитов (гонка имён = вторая гонка после режимов файлов).
7. **Ничего не удалено, карты не тронуты** — предложения поверх, аддитивно. Канонизация
   предложений в задачи — за Хозяином/волной; топ-10 по эффекту — раздел V документа.

## 2026-11-08 · Волна аудитора: АВГЕЕВЫ КОНЮШНИ

Мандат Хозяина: чистка реальная, не докладная. Все операции — машинные свидетельства в тексте коммитов и API.

| # | Операция | Объект | Свидетельство |
|---|---|---|---|
| 1 | FIX | universal-agent `release/manifest_sha256.txt` | пересборка: README.md c451d378→a8fef3a4; check.py integrity зелёный |
| 2 | FIX | polymath-os `README.md` | biome: пустая строка между hero и цитатой удалена |
| 3 | PIN | rumu `MANIFEST.json` | body_pin 0c46146e→5ecac138 (head singulyar:rumu), ДВОЙНОЙ ПИН |
| 4 | CLOSE | universal-agent PR#1, #2 | закрыты; dependabot groups «ПАРОМ» добавлен в dependabot.yml |
| 5 | MERGE | cell-swarm PR#5 | геном-клетка agryp; чек cell красный по протухшему секрету (issue #8) |
| 6 | ISSUE | cell-swarm #8 | РАНА: CELL_SWARM_DISPATCH_TOKEN 401×3 — обновить (только Хозяин) |
| 7 | SARCOPHAGUS | rumu | archived=true + README-указатель на тело в singulyar:rumu |
| 8 | SEAL | 5 веток-хвостов | бандлы+SHA256 в vault/branches-2026-11-08/ (agryp, domovoy, commons×2, rumu) |
| 9 | DELETE | 4 ветки | tool-catalog, ci-report, wave33, wave34 — после пломбы |
| 10 | PATCH | topics ×40 | таксономия кластер/предмет/форма; rumu 403 (архив read-only) |
| 11 | PATCH | homepage ×18+7+витрина | rtynbirf.github.io/#universe |
| 12 | COUNTERS | профиль, edinyy-svod | 25→26, 37→41; бейдж audited-2026-11-08 |
| 13 | NOTICE | markitdown README | «ПРИЁМНЫЙ ОРГАН» — форк-декларация |
| 14 | CREATE | Единое Сердце | tools/pulse_heart.py + .github/workflows/pulse-heart.yml (cron Пн 04:00) |
| 15 | CREATE | elevator-26.html | полувтоматизация W0-7 для Хозяина |
| 16 | STATUS | proposals ×15 | seed→planted с доказательствами в JSON |

Ничего не удалено без пломбы. rumu удалён из списка живых только в смысле «архивирован».

## Виток «КОСЯКИ» · 2026-11-08 (поздний) — полный нумерованный список недоделанного + правки

| # | Оп | Объект | Свидетельство |
|---|---|---|---|
| 1 | SWEEP | 41 репо | tools/account_sweep.py → audit/sweep-2026-11-08-r8.json: 7 проблем на входе |
| 2 | FIX-T | topics ×5 | PUT /topics: universal-agent, .github, release-vault, runtime-protocol, cell-rs → опись -r8b: topics<3 = НЕТ |
| 3 | TOOL | repo_inventory.py | починка: поля topics/homepage раньше не собирались (пустые в старых описях — не верить); + gh_list.py (user→installation фоллбек, санити-щит) |
| 4 | CREATE | account_sweep.py | здоровье дома живым API: ветки, CI, topics, homepage |
| 5 | DELETE | 2 ветки-хвоста | github-runbook upload-artifact-7 (tip 5a9e3ef9eb), voice-atlas-llm numpy-gte-2.5.4 (tip 553f34e6cb) — оба HTTP 204; PR не было |
| 6 | COUNTERS | витрина | index.html: 25→26, 2600+→2700+, 39→41 (коммит 583b141; живой HTTP: «41 WORLDS», «26 PUBLIC REPOS») |
| 7 | COUNTERS | профиль | banner.png + assets/account-portrait.png + alt: «39 worlds»→«41 worlds» (коммит db12949) |
| 8 | SEAL | 37 бандлов | vault/bundles-2026-11-08/: 41−4 (ярус B: singulyar 1625,8 МБ, voice-atlas-llm 101,5 МБ, ruvson-lyrics 514 МБ, H-PE11-PHOENIX 11,9 МБ); git bundle verify 0 битых; манифест 1:1; пломба партии в vault/MANIFEST.sha256 |
| 9 | CREATE | inventory-weekly.yml | еженедельник описи (Пн 05:17 UTC) + make_bundles.py (пломбы батчем) |
| 10 | DOC | KOSSYAKI-2026-11-08.md | полный нумерованный список: I-исправлено 12, II-косяки 12, III-блок Хозяина 10, IV-в работе роя 2, V-бэклог 155 issues |

Ветка-хвост `rumu/membrane-2026-11-05` и dependabot-хвосты `nous` не тронуты:
rumu — мембрана-пломба (не хвост), nous — правка без прямой команды Хозяина запрещена.
| 11 | FIX | snake-гонка | дубль generate-snake.yml (SHA256 = snake.yml байт-в-байт) удалён из rtynbirf; concurrency-группа; коммит 5b4e7e0; свидетельство: пары прогонов 12:38/12:40, loser failure «Push to output branch» |


---

## 2026-12-05 · ACCOUNT ORGANISM v2 · полный структурный проход 91 репозитория

- **Операция:** восстановлена актуальная архитектура аккаунта как единого организма специализированных репозиториев; создана целевая архитектура v2 и поимённая матрица ролей.
- **Свидетельство инвентаризации:** GitHub API вернул 91 репозиторий (90 активных, 1 archived); README прочитан для каждого; recursive Git tree получен для каждого (91/91, без truncated); корневой AGENTS.md найден во всех 91 деревьях.
- **Свидетельство реестров:** `index/projects.json` содержит 89 descriptors; среди активных GitHub repos отсутствует `phoenix-engine`. Archived `universal-agent` в активный SSOT не включается.
- **Свидетельство архитектурного долга:** `karta/README.md` сообщает 25 нераздекодированных репозиториев; старый `ARCHITECTURE.md` основан на инвентаре 2026-11-08 (40 репозиториев). Он сохранён, но помечен историческим и указывает на v2.
- **Новые артефакты:** `ARCHITECTURE-ACCOUNT-ORGANISM-v2.md` (blob SHA `5fc68135883486de42bb83619953ce5cf94c02db`); `REPOSITORY-ROLE-MATRIX-2026-12-05.md` (blob SHA `29ea7d4820216f2f115660c3d99773db96e669bc`). Матрица содержит 91 уникальную запись — проверено программно.
- **Ключевой обнаруженный разрыв:** несколько AGENTS-файлов заявляют канонический статус; утверждение о наследовании произвольного AGENTS.md через default community health files не подтверждается моделью GitHub. Нужен PR-based synchronizer с сохранением локальных правил.
- **Граница операции:** ни один репозиторий не удалён, не архивирован, не слит и не переписан; исходники и ветки органов не менялись. Это архитектурный/инвентарный этап, не завершённая реорганизация.
- **Ветка:** `feat/account-organism-architecture-2026-12-05`. Дальше — проверка CI и review; только затем волны исправления SSOT, закона агентов и typed relations.


## 2026-12-05 · ACCOUNT ORGANISM v2 · уточнение lineage и derived views

- После чтения README производных книг и оригиналов уточнены доказанные отношения: `github-doctrine` ← repo-doctrine + github-runbook; `ekonomika` ← red-thread-debt-audit + rent-mechanism-q43; `uace` ← uace-pml + uace-polymat; `lean-canon` ← POLYMATH-ATLAS-GESTALT-CANON + polymath-stckg-core; `domovoy` ← шесть органов дома; `ekspozicii` ← шесть текущих экспозиций + сохранённая предыдущая редакция языка; `ruvson` ← шесть мастерских органов.
- Подтверждено: `yazyk-skvoz-epohi` v21 — каноническая финальная редакция; `language-through-the-ages` — предыдущая редакция, сохранённая исторически. Предыдущие поколения `polymath-atlas` и `polymath-atlas-v107` сохранены отдельно от текущего Gestalt canon. Удаление не предлагается.
- `polymath-core`: README декларирует книгу общих органов, но показывает только главу `polymath-gen`; полнота покрытия оставлена UNKNOWN.
- Актуальные blob SHA после уточнений: architecture `c46140009c18d48c5e5a8ac6aa6d1a3a4028592a`; matrix `335732cd519c9d45f64aa07ac2e5cd6cc83df514`.


## 2026-12-05 · EXECUTABLE ACCOUNT ORGANISM GATE · SSOT repair

- **Live evidence:** GitHub repository listing returned 91 bodies: 90 active + 1 archived. The previous `index/projects.json` contained 89 active descriptors.
- **Direct repair:** added active `phoenix-engine` to `rtynbirf/index/projects.json`, with default-branch HEAD prefix `00e0d3088849`, size 1661 KB and repository description. Main commit: `b181aeb1e601fc2bd9fa909749db6f7a2bac796b`. Index now contains 90 active descriptors.
- **Executable gate:** added `tools/account_organism_gate.py`. It compares live inventory JSON, index SSOT and the 91-row role matrix; reports missing/extra/duplicate records and incomplete active descriptors. It is read-only and never infers undocumented edges or performs destructive actions.
- **Tests:** added `tests/test_account_organism_gate.py` with membership, archive handling, drift, duplicate and UNKNOWN-preservation cases; wired into `.github/workflows/smoke.yml`.
- **Run:** `python3 tools/repo_inventory.py`, then `python3 tools/account_organism_gate.py --inventory audit/inventory-YYYY-MM-DD.json --index ../index/projects.json --matrix REPOSITORY-ROLE-MATRIX-2026-12-05.md --json-out audit/account-organism-report.json`.
- **Boundary:** gate verifies membership and descriptor hygiene only. It does not claim semantic correctness of roles, prove graph edges, or audit every source file. Those require separate evidence-bearing checks.


## 2026-12-05 · PIN-DRIFT GATE · расширение доказательств

- `tools/repo_inventory.py` дополнен чтением `default_branch` и фактического commit SHA для каждого тела. Недоступный SHA остаётся null/UNKNOWN.
- `tools/account_organism_gate.py` сравнивает фактический HEAD с pinned `index.projects.json.ref`; короткий pin принимается только если он является префиксом фактического SHA. Расхождение = DRIFT; недоступный HEAD = PASS_WITH_UNKNOWN, не ложное отрицание.
- Добавлены тесты на pin drift и UNKNOWN; smoke run `47567609796` завершился SUCCESS.
- Граница: это membership + pin integrity, не доказательство корректности семантических ролей и межрепозиторных рёбер.


---


## 2026-12-06 · SITE ↔ REPOSITORY CROSSWALK · первый evidence-bearing проход

### 1. Границы и источники

Это аудит исходников GitHub, не заявление о проверенной браузерной доступности каждой опубликованной страницы. Все 51 локальных пути из 52 дверей реестра были получены из rtynbirf/singulyar@rumu через Contents API; ·56 — внешний адрес. Никаких репозиториев, веток или файлов продукта не создавалось и не удалялось.

Опорные снимки:
- аккаунт: 91 репозиторий = 90 active + 1 archived; существующая матрица polimat-hub/REPOSITORY-ROLE-MATRIX-2026-12-05.md содержит 91 уникальную запись (SHA 7a28d0f9c53bf3a71df4a4b7a45ccee437d5020e);
- архитектура аккаунта v2: polimat-hub/ARCHITECTURE-ACCOUNT-ORGANISM-v2.md (SHA c2023e52c03ce7bf6bb4569aa6b28ef474c33472);
- singulyar/data/versions.json @ rumu: SHA 330e9689557de055ae0f1cfb6049e9392f252957;
- singulyar/index.html @ rumu: SHA 71f9331de2bac18f6e48922a8d566e179d049c76;
- singulyar/sitemap.xml @ rumu: SHA af0f9e81e2f9ebd2471154e5665ef92ba048a115.

### 2. Полный реестр дверей ↔ репозиторий-носитель

В versions.json — 52 дверей (плюс хаб ·00). Все локальные реализации ниже находятся в одном репозитории singulyar@rumu; это доказательство физического носителя, но не утверждение, что каждый экран — самостоятельный продукт или что все его зависимости локальны.

| Дверь | Название | Файл / адрес | Носитель по исходнику |
|---|---|---|---|
| ·01 | КОГДА ТЕРЯЕМ | СИНГУЛЯР_01_Когда_теряем_157_голосов.html | singulyar@rumu |
| ·02 | РЕЗОНАНС | СИНГУЛЯР_02_РЕЗОНАНС_Когда_теряем_157_голосов.html | singulyar@rumu |
| ·02б | ФАБРИКА | СИНГУЛЯР_02_ФАБРИКА_эмерджентная_архитектура.html | singulyar@rumu |
| ·15 | ОРКЕСТРАТОР | СИНГУЛЯР_15_ОРКЕСТРАТОР.html | singulyar@rumu |
| ·16 | СУФЛЁР | СИНГУЛЯР_16_СУФЛЁР.html | singulyar@rumu |
| ·17 | ЗАЛ | СИНГУЛЯР_17_ЗАЛ.html | singulyar@rumu |
| ·18 | СОБЫТИЕ | СИНГУЛЯР_18_СОБЫТИЕ.html | singulyar@rumu |
| ·19 | ЧЕЛОВЕК | СИНГУЛЯР_19_ЧЕЛОВЕК.html | singulyar@rumu |
| ·20 | ФОНЕТИКА | СИНГУЛЯР_20_ФОНЕТИКА.html | singulyar@rumu |
| ·21 | ОБЩЕНИЕ | СИНГУЛЯР_21_ОБЩЕНИЕ.html | singulyar@rumu |
| ·22 | СВЯЗЬ | СИНГУЛЯР_22_СВЯЗЬ.html | singulyar@rumu |
| ·23 | КРУГ | СИНГУЛЯР_23_КРУГ.html | singulyar@rumu |
| ·24 | ПОЧТА | СИНГУЛЯР_24_ПОЧТА.html | singulyar@rumu |
| ·25 | КОШЕЛЁК | СИНГУЛЯР_25_КОШЕЛЁК.html | singulyar@rumu |
| ·26 | ЛИНИЯ | СИНГУЛЯР_26_ЛИНИЯ.html | singulyar@rumu |
| ·27 | ФУНДАМЕНТ | СИНГУЛЯР_27_ФУНДАМЕНТ.html | singulyar@rumu |
| ·28 | УЗЕЛ | СИНГУЛЯР_28_УЗЕЛ.html | singulyar@rumu |
| ·29 | СВОБОДА | СИНГУЛЯР_29_СВОБОДА.html | singulyar@rumu |
| ·30 | ТКАНЬ | СИНГУЛЯР_30_ТКАНЬ.html | singulyar@rumu |
| ·31 | ЛАДОМ | СИНГУЛЯР_31_ЛАДОМ.html | singulyar@rumu |
| ·32 | СЦЕНА | СИНГУЛЯР_32_СЦЕНА.html | singulyar@rumu |
| ·33 | ФОНД | СИНГУЛЯР_33_ФОНД.html | singulyar@rumu |
| ·34 | ДОМ ФОНДА | СИНГУЛЯР_34_ДОМ_ФОНДА.html | singulyar@rumu |
| ·35 | ВОПРОСЫ | СИНГУЛЯР_35_ВОПРОСЫ.html | singulyar@rumu |
| ·36 | СЛОВАРЬ | СИНГУЛЯР_36_СЛОВАРЬ.html | singulyar@rumu |
| ·37 | О ДОМЕ | СИНГУЛЯР_37_О_ДОМЕ.html | singulyar@rumu |
| ·38 | ПУЛЬС | СИНГУЛЯР_38_ПУЛЬС.html | singulyar@rumu |
| ·39 | ОРГАНИЗМ | organism-living-prototype.html | singulyar@rumu |
| ·40 | ГАРМОНИЯ | harmonia-prototype.html | singulyar@rumu |
| ·41 | НАМЕРЕНИЕ | hir-prototype.html | singulyar@rumu |
| ·42 | КОЛОНКА | СИНГУЛЯР_39_КОЛОНКА.html | singulyar@rumu |
| ·43 | ШТАБ РЕВИЗИИ | ШТАБ_РЕВИЗИИ_31.html | singulyar@rumu |
| ·44 | ПУЛЬТ ТЕЛЕФОНА | ЛАДОМ_ПУЛЬТ_ТЕЛЕФОН.html | singulyar@rumu |
| ·45 | ДОКУМЕНТАЦИЯ | ДОКУМЕНТАЦИЯ.html | singulyar@rumu |
| ·46 | УСТАНОВКА | ИНСТРУКЦИЯ_УСТАНОВКИ.html | singulyar@rumu |
| ·47 | ИНСТРУКЦИЯ ДОМА | ИНСТРУКЦИЯ_ДОМА.html | singulyar@rumu |
| ·48 | ПРОТОКОЛ ЭКРАНА | ПРОТОКОЛ_ВЫВОДА_НА_ЭКРАН.html | singulyar@rumu |
| ·49 | ПОДДЕРЖАТЬ | ДОКУМЕНТЫ/ПОДДЕРЖАТЬ.html | singulyar@rumu |
| ·50 | РАСТЕРИЗАТОР | ИНСТРУМЕНТЫ/растеризатор.html | singulyar@rumu |
| ·51 | ADAPTER-OS | БИБЛИОТЕКИ/adapter-os/prototype/index.html | singulyar@rumu |
| ·52 | ПРОТОТИП КОЛОНКИ | КОЛОНКА/prototype/index.html | singulyar@rumu |
| ·53 | СВЯЗЬ ЧЕЛОВЕКА | СИНГУЛЯР_53_СВЯЗЬ_ЧЕЛОВЕКА.html | singulyar@rumu |
| ·54 | ПИР | СИНГУЛЯР_54_ПИР.html | singulyar@rumu |
| ·55 | ЕДИНОЕ ОКНО | СИНГУЛЯР_43_ЕДИНОЕ_ОКНО_КОММУНИКАЦИИ.html | singulyar@rumu |
| ·56 | МЕГА-ПЛЕЕР | https://rtynbirf.github.io/ | rtynbirf.github.io |
| ·57 | КВАРТИРНИК | КВАРТИРНИК/КВАРТИРНИК.html | singulyar@rumu |
| ·58 | ЛАКОРНИЯ | streaming.html | singulyar@rumu |
| ·59 | МЕТА-МЕГА | metaplayer.html | singulyar@rumu |
| ·60 | КАРТА КАНАЛОВ | singulyar-search-prototype.html | singulyar@rumu |
| ·61 | ЛАДОМ v0.1 | ladom-prototype/index.html | singulyar@rumu |
| ·62 | ЛАДОМ v0.2 | ladom-v2/index.html | singulyar@rumu |
| ·63 | ПРОГОН ЯДРА | БИБЛИОТЕКИ/рантайм-намерений/prototype/index.html | singulyar@rumu |

### 3. Синхронизация реестра, навигации и sitemap

- sitemap.xml: 42 URL, из них 40 файловых страниц; отдельно присутствуют index.html и 404.html. Значения lastmod: 2026-10-14, 2026-10-15.
- 11 зарегистрированных локальных дверей отсутствуют в sitemap: ·49 ПОДДЕРЖАТЬ (ДОКУМЕНТЫ/ПОДДЕРЖАТЬ.html); ·50 РАСТЕРИЗАТОР (ИНСТРУМЕНТЫ/растеризатор.html); ·51 ADAPTER-OS (БИБЛИОТЕКИ/adapter-os/prototype/index.html); ·52 ПРОТОТИП КОЛОНКИ (КОЛОНКА/prototype/index.html); ·57 КВАРТИРНИК (КВАРТИРНИК/КВАРТИРНИК.html); ·58 ЛАКОРНИЯ (streaming.html); ·59 МЕТА-МЕГА (metaplayer.html); ·60 КАРТА КАНАЛОВ (singulyar-search-prototype.html); ·61 ЛАДОМ v0.1 (ladom-prototype/index.html); ·62 ЛАДОМ v0.2 (ladom-v2/index.html); ·63 ПРОГОН ЯДРА (БИБЛИОТЕКИ/рантайм-намерений/prototype/index.html).
- В навигации index.html обнаружены 5 HTML-пути вне versions.json: GALEREYA_MUZ.html, СВЯЗЬ/SINGULYAR-LINK-0.7.0/public/index.html, НООСЕТКА.html, cinema.html, kino.html.
- GALEREYA_MUZ.html существует; страница обозначает себя как дверь ·64, но отсутствует в versions.json и sitemap.
- НООСЕТКА.html существует как локальная страница, но отсутствует в реестре дверей.
- cinema.html и kino.html существуют вне реестра; их отношение к зарегистрированной streaming.html ещё нужно классифицировать как alias / historical variant / separate surface.
- Навигационная ссылка СВЯЗЬ/SINGULAR-LINK-0.7.0/public/index.html возвращает GitHub Contents API 404 на ветке rumu. Это подтверждает отсутствие файла по указанному пути в проверенной ветке, но не доказывает отсутствие отдельного репозитория или исторического артефакта.

### 4. Подтверждённые межрепозиторные рёбра

1. **СИНГУЛЯР ·21 ОБЩЕНИЕ —USES→ singulyar-llm.** Страница импортирует локальный БИБЛИОТЕКИ/adapter-os/llm.mjs (SHA b7092524f9f2e64cab8759dde2d849c66b1fbf65); модуль прямо объявляет источник весов rtynbirf/singulyar-llm, tag v0.8.0, браузерный локальный inference. SHA страницы ·21: 8953ab527cfbaa0a67d6ddf7cd31bb03fe2fe06a. Это реальная зависимость, а не сходство названий.
2. **СИНГУЛЯР ·01 и ·32 СЦЕНА —USES / DERIVES_FROM→ ruvson-lyrics.** ·01 называет тексты чистовиками ruvson-lyrics (SHA страницы fb9c4e386ba8bc0962c52a5b04df717e2d20c2bd). Встроенный корпус ·32 версии 2.3.0 указывает снимок чистовиков ruvson-lyrics n01–n65; массив содержит 71 запись (SHA страницы d0ae7dd1767c613d2ffc1706f619bc89e36e16eb). README ruvson-lyrics (SHA 6de5ffb5ad8d8a42eabcd0d4d09a9083f5b797bd) описывает фонд 71: 68 чистовиков + 3 ASR-транскрипции. Это lineage данных; отдельный репозиторий корпуса не отсутствует.
3. **СИНГУЛЯР ·02 РЕЗОНАНС —DOCUMENTS / LINKS_TO→ cell65-host.** В странице есть пакет установщика и скрипты заливки в rtynbirf/cell65-host (SHA страницы 5f7a0d0ef89573312a37d0f18e9f4bdfdbece97b). Это документированная/установочная связь, не доказательство runtime-зависимости страницы от хоста.
4. **noosetka —USES→ данные singulyar/noo/миры.json (по README/index репозитория noosetka).** Локальная singulyar/НООСЕТКА.html использует собственный noo-kernel.js и данные комнат. Следовательно, это две поверхности/проекции, не доказанный дубль одного приложения.
5. **fond-host —DOCUMENTED_FOR→ audio fund delivery.** README fond-host описывает CORS-доставку аудио-фонда; текущий singulyar/js/minus-fond.js формирует URL к raw.githubusercontent.com и cdn.jsdelivr.net, прямого вызова fond-host в этом проверенном потребителе нет. Ребро HOSTS остаётся **UNKNOWN / requires consumer audit**, а документация и фактический клиент требуют сверки.

### 5. Несовпадения и кандидаты, которые нельзя объявлять доказанными связями

- **Дверь ·56 «МЕГА-ПЛЕЕР».** versions.json указывает https://rtynbirf.github.io/. Исходник корневого index.html репозитория rtynbirf.github.io имеет title RTYNBIRF LΛBS — 41 Worlds. One Organism; в том же репозитории отдельный lacornia.html существует как самостоятельная страница. README-витрины продолжает описывать корень как Mega Player. Вероятное исправление — уточнить целевой URL ·56 до /lacornia.html, но сначала подтвердить intended route; live HTTP через браузерный источник в этом проходе не подтверждён.
- **Счётчики RUVSON.** versions.json сообщает песен=71, языков=197; его примечание разделяет 157 готовых языков и 40 языков конвейера. Страница ·01 показывает 62 трека / 61 песню и 157 языков. Эти поля могут отражать разные срезы (готово / всего / очередь), поэтому это не объявляется ложью без семантической сверки; labels и источник счётчика надо привести к единому контракту.
- **Кандидаты без доказанного ребра из страниц:** combain-v2 ↔ ·22 «Связь»; voice-atlas-llm ↔ ·20 «Фонетика»; polymath-os / polymath-multiagent ↔ ·41/·63; polymath-stckg-core и USE ↔ семантические поверхности Singulyar. Репозитории существуют и имеют роли в матрице, но inspected page sources не дают достаточного доказательства USES/IMPLEMENTS. Статус — **UNKNOWN / candidate**, не FALSE.
- SINGULAR-LINK — отдельная проблема маршрута/артефакта. 404 по пути в singulyar@rumu не является доказательством, что нужно создать новый репозиторий.

### 6. Принцип выделения репозитория — внешние инженерные ориентиры

Репозиторий отделяется не по названию страницы, а при наличии самостоятельной границы: единая ответственность / bounded context, собственный стабильный интерфейс, независимое изменение и выпуск, слабая связанность и отдельный lifecycle. Если компоненты часто меняются вместе, атомарные изменения и общая CI дают основание оставить их в monorepo. Если граница неясна — сначала более крупная связная единица, затем разделение при доказанной независимости. Практические источники:
- Microsoft Azure Architecture Center, Identify microservice boundaries: https://learn.microsoft.com/en-us/azure/architecture/microservices/model/microservice-boundaries
- GitLab Engineering ADR 001, Tooling repository strategy: https://handbook.gitlab.com/handbook/engineering/architecture/design-documents/mfe_platform/decisions/001_tooling_repository_strategy/
- GitHub Docs, About code owners: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners

### 7. Вердикт и следующий проход

**На текущих доказательствах новый репозиторий не обоснован.** 51 локальная дверь физически реализована в singulyar; отдельные самостоятельные органы уже имеют репозитории. Найденные долги сейчас — синхронизация реестра/sitemap, неверно уточнённый внешний маршрут ·56, счётчики/происхождение данных, недоказанные runtime-рёбра и один путь SINGULAR-LINK с API 404.

Следующая волна:
1. классифицировать 5 навигационных путей вне реестра и 11 дверей вне sitemap;
2. подтвердить правильный URL двери ·56 и назначение lacornia.html;
3. свести контракт счётчиков/корпуса RUVSON (62/61 ↔ 68 clean + 3 ASR ↔ 71 total; 157 ready + 40 pipeline = 197);
4. проверить всех потребителей fond-host и зафиксировать фактическое HOSTS-ребро либо устаревшую документацию;
5. проверить контракт Singulyar ↔ ST-CKG/USE и соседние механизмы ·20/·22/·41/·63;
6. только после этого принимать решение о выделении/создании самостоятельных репозиториев.

**Граница этого прохода:** только read-only исследование исходников и append-only запись результатов; без миграций, удаления, переписывания истории и создания новых репозиториев. UNKNOWN сохранён.


---



## 2026-12-06 · SITE CROSSWALK FOLLOW-UP · sitemap and route classification

Дополнительный проход по HTML-метаданным 11 локальных дверей, отсутствующих в sitemap, и 5 навигационных путей вне versions.json.

### Sitemap exclusions: intentional vs unexplained

- ·49 ПОДДЕРЖАТЬ: robots = noindex, nofollow. Исключение из sitemap объяснимо и должно остаться.
- ·50 РАСТЕРИЗАТОР: title прямо говорит «инструмент дома, не дверь». Ошибка здесь в типе сущности реестра, а не только в sitemap.
- ·51 Adapter OS prototype, ·52 Column prototype, ·57 Квартирник, ·58 streaming, ·59 metaplayer, ·60 search prototype, ·61 Ladom v0.1, ·62 Ladom v0.2, ·63 Intent Runtime prototype: в проверенных HTML нет meta robots noindex. Отсутствие в sitemap не объяснено явной директивой; нужно решить отдельно для product pages и prototype surfaces. Не добавлять автоматически до классификации.
- Для ·59 metaplayer.html title сообщает «дверь 44», тогда как versions.json регистрирует файл как ·59 МЕТА-МЕГА. При этом файл ·44 ЛАДОМ_ПУЛЬТ_ТЕЛЕФОН.html сам описывает архив мобильного пульта ·44. Это внутренний numbering drift, а не основание перенумеровывать двери автоматически.

### Навигационные поверхности вне реестра

- cinema.html, kino.html и streaming.html имеют одинаковые title и description («ЛАКОРНИЯ — личный кинотеатр BL/GL»), но разные blob SHA и размеры (103 848 / 103 130 / 110 254 байта). Canonical link отсутствует во всех трёх. Это варианты одной предметной поверхности, но не байт-в-байт дубли; нужен выбор canonical route и сохранение истории вариантов.
- GALEREYA_MUZ.html — самостоятельная страница, прямо называющая себя дверью ·64; в HTML нет noindex. Кандидат на добавление в door registry и sitemap после проверки содержимого/владельца данных.
- НООСЕТКА.html — самостоятельная локальная карта миров; в HTML нет noindex. Классифицировать как service surface или дверь и связать с отдельным repo noosetka только при наличии интерфейсного контракта.
- СВЯЗЬ/SINGULAR-LINK-0.7.0/public/index.html: путь не найден в проверенной ветке rumu; у singulyar нет ref main, поэтому проверка main невозможна. Страница ·22 СВЯЗЬ не содержит упоминаний SINGULAR-LINK или combain-v2 в проверенном исходнике. combain-v2 существует как самостоятельный self-hosted messenger, но связь с дверью ·22 не доказана.

### Дополнительный вердикт

Из 11 sitemap omissions: один явный noindex (·49), один объект ошибочно типизирован как дверь (·50), девять без noindex (·51, ·52, ·57–·63). Поэтому следующий шаг — классификация surface lifecycle, а не массовая генерация sitemap.


---



## 2026-12-06 · CORRECTION + SINGULYAR-LINK BOUNDARY + REAL RUVSON PILOT

### A. Correction to the previous SINGULAR-LINK finding

Withdraw the earlier claim that the SINGULAR-LINK page path returned 404. The exact folder spelling is **SINGULYAR-LINK** (with Y): the root Singulyar index links to СВЯЗЬ/SINGULYAR-LINK-0.7.0/public/index.html, which exists on branch rumu. The earlier negative result came from my query spelling SINGULAR-LINK without Y. This was an audit-query error, not a missing file or broken route. Preserve the earlier observation as a revision trail, but do not use it as current evidence.

Current source pins:
- folder entry point: СВЯЗЬ/SINGULYAR-LINK-0.7.0/public/index.html (SHA 51502840…);
- package.json (SHA f58798481138e0f7d83f93eed670e171788b1d53);
- Dockerfile (SHA 01adb87d777ac4f517ccf9680554256a8be65118);
- server/index.mjs (SHA 44d2fce244fd11c0f911f1e7cd419a336fe232b8);
- public/app.js (SHA 3eb93ab576278861e5b3f420a6db992c87e82de6);
- public/use-translation-bridge.js (SHA c8761cb6e2d75d5c8b42d4e9a1715055a48c2c00);
- public/use-result-transport.js (SHA c7cd4c842d98686ee787e5336e42fe39ce9a4924);
- tests/use-translation-bridge.test.mjs (SHA dd2d69702dbdb9a3decb3ef908660a8a6f2ac016);
- tests/use-result-transport.test.mjs (SHA a05e466290debc0bd15346266aceacccd4aeee5b).

### B. Repository boundary: SINGULYAR-LINK

package.json declares name=singulyar-link, version=0.7.0, private=true, Node >=20, dependencies werift and ws, and independent start/test/check/test:e2e scripts. The folder has its own server entry point, Dockerfile, PWA public surface, translation core, transport bridges and tests. This is a **HIGH-CONFIDENCE REPOSITORY-EXTRACTION CANDIDATE**, not an absent implementation: the code already exists inside singulyar.

The current evidence supports independent build/run/test boundaries. Before extraction, verify independent release ownership and deployment lifecycle, enumerate every relative asset and workflow dependency, then split history with git subtree/filter-repo rather than copying files. Preserve the old site route as a compatibility link/redirect and update account index, site registry, CI pins and relation ledger. Do not merge this product into combain-v2: combain-v2 has a different Express/SQLite persistent-messenger architecture; no shared code or direct dependency was found.

### C. USE bridge state: contract exists; live UI wiring remains unproven

The Singulyar Link folder contains use-translation-bridge.js and use-result-transport.js, with tests. The peer workflow polimat-multiagent/.github/workflows/use-integration-tests.yml (SHA 38df5519e888d1a6bdb4b9c940051a3aac576b78) pins the Singulyar source at commit 53024d7… and runs peer integration tests, including use-result-transport.test.mjs. Therefore the bridge contract is CI-tested at the peer level; do not claim that transport tests are wholly absent.

However, public/app.js does not import either bridge module. It uses its existing local translateIncoming / translate.js path. The current UI therefore has no observed runtime call through the USE result transport. The bridge modules and their peer tests prove component-level contract compatibility, not a live user-to-USE transaction.

The current USE task register (SHA 2a15f11dd7e0fee6c97463300c74f1f067606c86) marks USE-019/020 as completed and USE-056 (real RUVSON pilot) as OPEN. USE-050/051/054/055 also require state/acceptance reconciliation: task rows remain OPEN in places where the prose references closed/merged PRs or peer CI. PR #56 was explicitly closed as superseded by PR #68. The task register remains the authority for task state, but it should record whether OPEN means implementation absent, acceptance pending, or live pilot not run.

### D. RUVSON track 64: exact source is available and matched

At rtynbirf/ruvson commit d848e304890b01998585da0a293c9041bb4d0ea7, manifest glavy/ruvson-lyrics/download/RUVSON_ТЕКСТЫ_71_ПЛОМБЫ.json has SHA f1a5c8f741b41997464d638d919f89c9fe24bead and counts 71 songs = 68 clean + 3 ASR. Entry n=64:
- title: Когда теряем (feat OutShadow)
- source: ruvson-lyrics/download/64_Когда_теряем_feat_OutShadow_ЧИСТОВИК.txt
- YouTube ID: rWpYxmFjm9g
- duration: 3:51
- manifest sha256_source: f4de2cb47f4f6d1cd7cee011c6a1dd6d111cd87f68d4ea1f35a058801a4ae591

The same source file in rtynbirf/ruvson-lyrics and the mirrored rtynbirf/ruvson/glavy/ruvson-lyrics has identical Git blob SHA d340c7d697db750a9428b97412b4ae94cb2a6944. In singulyar/СИНГУЛЯР_32_СЦЕНА.html (SHA d0ae7dd1767c613d2ffc1706f619bc89e36e16eb), the song object with id rWpYxmFjm9g contains 48 lyric lines; normalized comparison with the canonical source file is exact 48/48. This is a verified pilot source, not a guessed title match.

### E. Actual end-to-end gap and next implementation

The next implementation is not to invent another Semantic Core repository. It is to complete the existing USE path on the real track64 source:
1. Bind the track64 source bytes, source SHA256, song ID and provenance into a StartRun/source-evidence contract.
2. Wire the existing browser translation bridge and result transport into the actual Singulyar user flow (page32 or an explicitly chosen review surface); app.js currently does not do this.
3. Use the existing authenticated capability flow and USE translation-result ingress; retain processor/model/version, language pair, output hash and uncertainty.
4. Return a ReviewPackage to the live Singulyar session, capture one authenticated HumanChoice, and send the decision/evidence back to USE.
5. Verify the full round trip on track64, including source preservation, processor results, semantic audit, review decision, outbox/readback/replay and Nemoy witness.
6. Only after that, decide whether the SINGULYAR-LINK extraction is an independent repo release or remains a separately versioned package inside the Singulyar monorepo.

### F. Repository creation boundary

No new repository has been created. The available GitHub connection can update existing repositories and create branches/PRs, but it does not expose a repository-creation operation. The extraction candidate and history-preserving migration contract are now documented; do not pretend a new repository exists.
