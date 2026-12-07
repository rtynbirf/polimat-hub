# CHANGELOG тела «polimat-hub»
# Формат: Keep a Changelog, даты UTC, каждое изменение = факт (SHA), не намерение.
# Генерируется из релизной базы (М-27); релизы дома уже стоят — база не пустая.

## [Unreleased]
### Added
- master-118 runtime: dispatcher-backed worker evidence lifecycle proven end-to-end on RT-01 — evidence schema gate in `dispatcher.py` (submit format-checks base_sha/head_sha/patch_sha256/test_results; verify(PASS) requires the full set), `reopen` transition (FAILED/BLOCKED → READY with preserved attempt count), 9 dispatcher contract tests (`a684ef0d` source digest), cycle evidence bundle `execution/master-118/runtime/cycles/RT-01/` (7 independent audit rounds, 15 findings, all remediated: VERIFIER-ROUNDS.md; final PASS by independent-verifier:agent-50f0f5fa, verified head `a5742af`, dispatcher journal of 37 events) (#125).
- law of the house v2.2: ontology НАШИ = СВОЙ + ЧУЖОЙ (СВОЙ = in-process, ЧУЖОЙ = not-in-process) published in RITUAL/ЗАКОН-ДОМА.md §0 by the owner's word of 2026-12-07 (#124).
### Changed
### Fixed

<!--
Шаблон записи:
## [x.y.z] - 2026-12-DD
### Added
- что добавлено (SHA коммита, issue)
-->
