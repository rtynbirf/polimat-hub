<<<<<<< Updated upstream
# СВЯЗЬ-СТРАЖ · состояние цепей 2026-12-21T23:14:38Z

Вердикт: **BROKEN** · chain_ok = **False** · watch HEAD `a7f61798c3f688b72c946d8c0a461f7a8b34c4db`
=======
# СВЯЗЬ-СТРАЖ · состояние цепей 2026-12-22T06:59:05Z

Вердикт: **BROKEN** · chain_ok = **False** · watch HEAD `e2163ab7626231c70d136eef6b913a11e93ce97a`
>>>>>>> Stashed changes

## singulyar-site — INTACT
_СИНГУЛЯР: data/versions.json (производитель, ветка rumu) → сайт (приложение) → Pages runtime_
| звено | состояние | факты |
|---|---|---|
<<<<<<< Updated upstream
| producer_artifact (OK) | **INTACT** | artifact fresh and consistent · repo=rtynbirf/singulyar · branch=rumu · path=data/versions.json · ts=2026-12-12T10:18:10Z · age_hours=228.94 |
=======
| producer_artifact (OK) | **INTACT** | artifact fresh and consistent · repo=rtynbirf/singulyar · branch=rumu · path=data/versions.json · ts=2026-12-12T10:18:10Z · age_hours=236.68 |
>>>>>>> Stashed changes
| consumer_reference (OK) | **INTACT** | 'versions.json' referenced by index.html · repo=rtynbirf/singulyar · branch=rumu · must_contain=versions.json |
| runtime_deploy (OK) | **INTACT** | deployed commit == source branch HEAD, deploy success · repo=rtynbirf/singulyar · branch=rumu · deployed_sha=af8148f2fa07f5f6e5983ccecdf88935beb21f17 · head_sha=af8148f2fa07f5f6e5983ccecdf88935beb21f17 · deploy_status=success |

## homepage-counters — BROKEN
_Корневой сайт: numbers.json (wave3-numbers, продюсер) → приложение (потребитель) → Pages runtime_
| звено | состояние | факты |
|---|---|---|
<<<<<<< Updated upstream
| producer_artifact (РАЗРЫВ) | **BROKEN** | count mismatch: artifact says 91, live API says 92 · repo=rtynbirf/rtynbirf.github.io · branch=main · path=numbers.json · ts=2026-12-15T09:39:20Z · age_hours=157.59 · live_public_repos=92 · artifact_count=91 |
| consumer_reference (OK) | **INTACT** | 'numbers.json' referenced by index.html · repo=rtynbirf/rtynbirf.github.io · branch=main · must_contain=numbers.json |
| runtime_deploy (ЖЁЛТ) | **DEGRADED** | deployed SHA 0617e7a6bf behind HEAD 375f149c5a (by 2 commits), but served content matches HEAD — deploy lag on non-served/low-value commits · repo=rtynbirf/rtynbirf.github.io · branch=main · deployed_sha=0617e7a6bfcb79ffc182728567b07808fccf409c · head_sha=375f149c5ad83401369982a83d32aac65ab53f40 · deploy_status=success · head_ahead_by=2 · probe numbers.json: MATCH · probe index.html: MATCH · probe svyaz/index.html: MATCH |
=======
| producer_artifact (РАЗРЫВ) | **BROKEN** | count mismatch: artifact says 91, live API says 92 · repo=rtynbirf/rtynbirf.github.io · branch=main · path=numbers.json · ts=2026-12-15T09:39:20Z · age_hours=165.33 · live_public_repos=92 · artifact_count=91 |
| consumer_reference (OK) | **INTACT** | 'numbers.json' referenced by index.html · repo=rtynbirf/rtynbirf.github.io · branch=main · must_contain=numbers.json |
| runtime_deploy (ЖЁЛТ) | **DEGRADED** | deployed SHA 4c4106d620 behind HEAD acce42d28d (by 2 commits), but served content matches HEAD — deploy lag on non-served/low-value commits · repo=rtynbirf/rtynbirf.github.io · branch=main · deployed_sha=4c4106d6205ba3d25a8271fe40ecbc5f34525638 · head_sha=acce42d28db786370c99d74cbfdd5b036a5cc815 · deploy_status=success · head_ahead_by=2 · probe numbers.json: MATCH · probe index.html: MATCH · probe svyaz/index.html: MATCH |
>>>>>>> Stashed changes

## karta-projection — UNKNOWN
_КАРТА: karta.json (nightly-производитель) → karta.md (человеческая проекция со штампом прогона); Pages runtime отсутствует по конструкции_
| звено | состояние | факты |
|---|---|---|
<<<<<<< Updated upstream
| producer_artifact (?) | **UNKNOWN** | artifact count field/regex not found · repo=rtynbirf/karta · branch=main · path=karta.json · ts=2026-12-21T13:36:52Z · age_hours=9.63 · live_public_repos=92 |
=======
| producer_artifact (?) | **UNKNOWN** | artifact count field/regex not found · repo=rtynbirf/karta · branch=main · path=karta.json · ts=2026-12-21T13:36:52Z · age_hours=17.37 · live_public_repos=92 |
>>>>>>> Stashed changes
| projection_stamp (OK) | **INTACT** | projection stamp matches producer run · repo=rtynbirf/karta · branch=main · path=karta.md · stamp=2026-12-21T13:36:52Z · delta_hours=0.0 |
| runtime_deploy (—) | **NOT_APPLICABLE** | no published runtime for this chain (by construction) |

