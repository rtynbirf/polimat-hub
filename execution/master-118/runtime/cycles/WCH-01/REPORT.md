# Цикл 004 — WCH: страж связи + ремонт пойманных разрывов (2026-12-09)

Приказ хозяина: «сделать так, чтобы система сама обнаруживала потерю связи
между производителем данных, приложением и опубликованным runtime».

## Что исполнено

1. **WCH-01 СВЯЗЬ-СТРАЖ** (PR #130, merge d9f2f6a): `tools/chain_watch.py` —
   живой обход трёх реальных цепей по API, честные состояния звеньев
   (INTACT / DEGRADED / UNKNOWN / STALE / BROKEN; UNKNOWN ≠ FALSE), истина
   деплоя = deployments API, пломба прогона ботом в `reports/chain-state.json`,
   дедуплицированный тикет-сирена, 14 герметичных тестов, cron 2ч + dispatch.
   Первый же живой прогон поймал **2 реальных разрыва** — родился с находками,
   не с зелёной ложью.

2. **WCH-02** (PR #18 → rtynbirf.github.io, merge d5d075a): разрыв
   homepage-counters был продюсером-сиротой — numbers.json писался, приложение
   не читало (index.html вообще без fetch). Ремонт: реальный потребитель —
   `fetch('numbers.json')`, живой счётчик repos + штамп прогона в tooltip;
   хардкод остаётся fallback-ом (fallback over lies, ноль подозрителен).

3. **WCH-03** (PR #39 → karta, merge c62ce6e): разрыв karta-projection —
   проекция karta.md не писалась никем с 2026-11-29 (генератор писал только
   README+karta.json, nightly коммитил только их). Ремонт по конструкции:
   gen_karta.py пишет karta.md тем же прогоном (близнец README, штамп внутри
   тела), nightly коммитит, КРИТИК роняет сборку на проекции-сироте (exit 5).

4. **WCH-04** (PR #131, merge 606c409): вскрыт тихий слепой тик — шаг workflow
   не передавал токен, скрипт ходил анонимно (60 req/ч на runner-IP) и все
   звенья падали в UNKNOWN за 0.6с. Ремонт: GH_TOKEN=GITHUB_TOKEN.

5. **WCH-05** (PR #132, merge db99bae): пломба пала в гонке с pentad-тиком —
   `git pull --rebase --autostash` после `git add` возвращал изменения
   unstaged → commit без индекса → exit 1, живой вердикт не лежал в репо.
   Ремонт: pull до add.

## Независимая верификация

Аудитор — chain-watch[bot] (CI-канал, не руки воркера): запломбированный тик
284d2a3 на main: **broken=none**, singulyar-site **INTACT**, karta-projection
**INTACT** (projection stamp matches producer run), homepage-counters —
producer INTACT + consumer INTACT + runtime DEGRADED (лаг деплоя на
нескриптовых pentad-тиках, served content matches HEAD).

## Honesty ledger

- UNKNOWN ≠ FALSE соблюдён: слепой тик (15:20Z) честно записал UNKNOWN, а не
  зелёный; слепота вскрыта и отремонтирована, а не замаскирована.
- DEGRADED остаётся честным жёлтым: лаг деплоя на коммитах pentad-тиков не
  скрывался под INTACT.
- karta.md = близнец README того же прогона — конструктивное решение, не
  самоподделка штампа: штамп ставит генератор прогона, а не человек.
- Остаточные риски: страж зависит от квоты GITHUB_TOKEN (1000+/ч); при её
  исчерпании — снова честный UNKNOWN; воспринимаемость karta.md человеком не
  проверялась (проверялась связность, не читаемость).

## Очередь не брошена

FSM: VALID: 31 task; INV-02, AUD-01, SIN-01 — READY, LAW-01 ждёт
HUMAN_APPROVAL. Одно другое не исключает.
