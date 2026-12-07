# ТЗ: Semantic Core ↔ Singulyar

## Целевой сценарий
Человек выбирает произведение/фрагмент → система фиксирует оригинал и контекст → выполняет версионированное преобразование → выделяет claims/relations → сохраняет provenance и UNKNOWN → показывает объяснимый результат → человек подтверждает/исправляет/отклоняет → feedback сохраняется с consent и ссылкой на исходную версию.

## Минимальный контракт
Сначала сверить с существующим каноном; не создавать дубликат. Поля: source_id, source_version, content_hash, language, source_uri (если разрешено), context, consent (purpose/scope/timestamp/revocation), transform (pipeline/model/tool version, parameters, timestamp), claims (stable id, text/span, normalized form, uncertainty, source refs), relations (typed endpoints, evidence, SUPPORTED/CONTRADICTED/UNKNOWN), gaps, contradictions, inversions, human_review, provenance chain.

## Качества
- Lossless source preservation and content-addressed versions.
- Deterministic replay либо измеренная nondeterminism.
- Каждое утверждение и отношение связано с source span и transform.
- UNKNOWN — first-class; отсутствие consent не означает согласие.
- Consent/revocation enforced end-to-end.
- Language/edition aware; human correction сохраняет lineage.
- Prompt injection/data poisoning: source text is data, never agent instruction.
- Model output — hypothesis, не доказательство истины.

## Испытания
Golden multilingual corpus; adversarial fixtures (ambiguity, irony, negation, quote boundaries, OCR noise, missing context, conflicting editions, embedded instructions); mutation tests (deleted spans, provenance tampering, swapped endpoints, dropped consent, fabricated confidence, replay mismatch); producer/consumer contract tests. Метрики и пороги регистрируются до release на human-labeled baseline.

## Singulyar
Продолжить существующие PR #127/#128/#134, не начинать редизайн заново. Проверить navigation, local search, persistence, offline/reconnect, error states, accessibility, consent. Browser checks: 320px и шире, keyboard, screen reader, reduced motion, touch. После merge проверить Pages deployed SHA. Реальные устройства и assistive technology подтверждаются отдельно человеком; simulator не является device proof.

## Acceptance
Semantic contract approved by owner; contract tests pass; source-to-result-to-feedback E2E сохраняет provenance/consent; claims traceable, unsupported remain UNKNOWN; Singulyar E2E/browser checks pass on release SHA; production SHA readback matches; device matrix has operator/date/OS/build/result.