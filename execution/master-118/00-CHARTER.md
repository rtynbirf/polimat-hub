# Устав исполнения master issue #118

## Миссия
Довести существующий организм аккаунта rtynbirf до работающего Semantic Core Device: человек передаёт текст и контекст; система сохраняет оригинал, provenance и consent; выделяет смысловые структуры, отношения, противоречия и пробелы; сохраняет UNKNOWN; предоставляет объяснимую проверку и поддерживает человеческий выбор. Singulyar — живая среда этого взаимодействия.

## Неприкосновенные правила
1. UNKNOWN ≠ FALSE. Недостаток данных не является успехом.
2. Evidence before status. DONE только с проверяемыми доказательствами и независимой приёмкой.
3. Preserve source. Не терять оригинал, контекст, provenance, версию преобразования и согласие.
4. One source of truth. Не создавать дубликаты SSOT, схемы или runtime.
5. Additive first. Сначала совместимый адаптер; миграции и удаления — отдельным планом.
6. Human authority. Не менять visibility, secrets, consent, production и пользовательские данные без полномочия.
7. No false autonomy. Триаж, план или зелёный workflow не доказывают реализацию.
8. No destructive default. Запрещены force-push, переписывание истории, удаление repos/branches/releases и обход protection.
9. Reproducibility. Фиксировать repo, base/head SHA, команды, результаты, run IDs и deployed SHA.

## Стартовый протокол
Для каждого repo: снять live metadata и HEAD; прочитать AGENTS.md, README, INITIATIVES и test instructions; проверить issues/PRs/branches; определить роль по матрице и подтвердить кодом; сформировать bounded plan, риски, rollback и проверки. Только затем менять файлы.

## Отчёт агента
task_id, repo, base_sha, head_sha, changed_paths, before/after, test commands/results, workflow URLs, PR URL, deployment/runtime evidence, limitations, residual risks, next owner. Секреты и персональные данные не включать.

Физические device/assistive-tech проверки, production smoke без readback, consent, legal/visibility decisions и семантическая истинность не закрываются эвристикой. Использовать AWAITING_HUMAN или BLOCKED.