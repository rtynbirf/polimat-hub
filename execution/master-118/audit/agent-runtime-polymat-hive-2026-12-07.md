# AGT-01 · Карта фактического agent runtime и safety controls

Дата проверки: 2026-12-07  
Репозиторий: https://github.com/rtynbirf/polymat-hive  
Область: default branch `main`; статический аудит workflow и документации. Это не динамический security test.

## Вывод

**Статус: SUBMITTED / требуется независимая приёмка.** В репозитории есть работающий opt-in triage workflow и отдельный read-only auditor. Это не автономный coding swarm и не end-to-end исполнитель разработки.

## Фактический runtime

| Компонент | Триггер / исполнение | Права и эффект |
|---|---|---|
| Triage agent | `.github/workflows/triage-agent.yml`; событие `issues:labeled`, только при добавлении `🤖 экипаж` | `contents: read`, `issues: write`; публикует allowlisted labels/comment через pinned Singulyar actions |
| Copilot CLI | Первый этаж, pinned CLI `1.0.120`; секрет `COPILOT_PAT` | Ошибка/отсутствие Copilot переводит на локальный этаж |
| Local GGUF | Qwen2.5-0.5B-Instruct Q4_K_M на Actions runner; fallback | Модель загружается на runner; внешняя загрузка модели/пакета присутствует, поэтому формулировка «полностью offline» для всего workflow неверна |
| Instinct fallback | Эвристики при неразборчивом/недоступном model output | Может выдать generic fallback; качество не гарантируется |
| Evidence audit | Второй job `audit`, read-only permissions; receipt, EIR JSONL/checkpoint, remote issue readback | Проверяет hash chain, marker comment, labels, postcondition и семантические эвристики; не пишет в GitHub |

## Подтверждённые защитные границы

- Явный opt-in через добавление `🤖 экипаж`; открытие issue само по себе не запускает агент.
- Concurrency сериализуется по номеру issue; in-progress run не отменяется.
- Checkout использует `persist-credentials: false`.
- Модельный input обозначен как недоверенные данные; prompt запрещает следовать встроенным инструкциям и заявлять о выполненных действиях.
- Результат ограничивается allowlist меток и проверяемым Agent Message receipt.
- Внешняя запись делегирована pinned Singulyar EIR actions; workflow не имеет `contents: write`.
- Отдельный audit job имеет только read permissions и не меняет issue.
- Публикация статуса `SUCCESS` запрещена без отдельного семантического аудитора.

## Ограничения и открытые риски

1. Нет доказательства автономного изменения кода, создания PR или исполнения произвольных задач. README прямо указывает, что triage agent не пишет код и не создаёт PR.
2. Live pilot зафиксировал один operational pass и безопасный отказ при replay с изменённым fingerprint, но same-payload replay success ещё не продемонстрирован; semantic quality была неудовлетворительной (англоязычный и общий ответ на русскую задачу).
3. Семантический аудит — детерминированная эвристика, не human/second-model truth judgment; PASS не доказывает фактическую истинность.
4. Локальный GGUF fallback всё равно требует скачивания модели и wheel с внешних источников; значит «без внешнего сервиса» не равно «без внешней сети».
5. Доступ `issues: write` у triage job шире read-only; фактическая публикация ограничена adapter policy, но этот boundary требует отдельного тестирования злоупотреблений/компрометации action.
6. Статический просмотр не доказывает runtime isolation, устойчивость к prompt injection, секретоутечки, корректность allowlist на всех путях, или отказоустойчивость при недоступном API.

## Что требуется для закрытия AGT-01

- Независимая проверка текущего main SHA и workflow/action pins.
- Сопоставление permissions каждого job с минимально необходимыми.
- Проверка тестов parser, validator, EIR adapter и auditor на текущем SHA.
- Запись проверяющим отдельного verdict с точным SHA.

## Источники

- `README.md`
- `AGENTS.md`
- `agents/CREW.md`
- `.github/workflows/triage-agent.yml`
- `.github/workflows/protocol-verify.yml`
- `.github/workflows/witness-swarm.yml`
- `docs/agent-message-live-pilot.md`
- `scripts/audit_agent_message.py`

