<<<<<<< Updated upstream
# СВЯЗЬ-СТРАЖ · состояние цепей 2026-12-22T21:40:06Z

Вердикт: **STALE** · chain_ok = **False** · watch HEAD `c54b2807ad293d4947e5c82191e0abd3bb035a87`
=======
# СВЯЗЬ-СТРАЖ · состояние цепей 2026-12-23T01:12:55Z

Вердикт: **STALE** · chain_ok = **False** · watch HEAD `76e5f8121cb10f23e9cc00f980a09d851d8e9231`
>>>>>>> Stashed changes

## singulyar-site — INTACT
_СИНГУЛЯР: data/versions.json (производитель, ветка rumu) → сайт (приложение) → Pages runtime_
| звено | состояние | факты |
|---|---|---|
<<<<<<< Updated upstream
| producer_artifact (OK) | **INTACT** | artifact fresh and consistent · repo=rtynbirf/singulyar · branch=rumu · path=data/versions.json · ts=2026-12-12T10:18:10Z · age_hours=251.36 |
=======
| producer_artifact (OK) | **INTACT** | artifact fresh and consistent · repo=rtynbirf/singulyar · branch=rumu · path=data/versions.json · ts=2026-12-12T10:18:10Z · age_hours=254.91 |
>>>>>>> Stashed changes
| consumer_reference (OK) | **INTACT** | 'versions.json' referenced by index.html · repo=rtynbirf/singulyar · branch=rumu · must_contain=versions.json |
| runtime_deploy (OK) | **INTACT** | deployed commit == source branch HEAD, deploy success · repo=rtynbirf/singulyar · branch=rumu · deployed_sha=97bccb8faa60e6dfaed286bbf7dc6e82e417eb69 · head_sha=97bccb8faa60e6dfaed286bbf7dc6e82e417eb69 · deploy_status=success |

## homepage-counters — STALE
_Корневой сайт: numbers.json (wave3-numbers, продюсер) → приложение (потребитель) → Pages runtime_
| звено | состояние | факты |
|---|---|---|
<<<<<<< Updated upstream
| producer_artifact (ПРОТУХЛО) | **STALE** | producer data is 180.0h old (limit 168h) · repo=rtynbirf/rtynbirf.github.io · branch=main · path=numbers.json · ts=2026-12-15T09:39:20Z · age_hours=180.01 |
=======
| producer_artifact (ПРОТУХЛО) | **STALE** | producer data is 183.6h old (limit 168h) · repo=rtynbirf/rtynbirf.github.io · branch=main · path=numbers.json · ts=2026-12-15T09:39:20Z · age_hours=183.56 |
>>>>>>> Stashed changes
| consumer_reference (OK) | **INTACT** | 'numbers.json' referenced by index.html · repo=rtynbirf/rtynbirf.github.io · branch=main · must_contain=numbers.json |
| runtime_deploy (ЖЁЛТ) | **DEGRADED** | deployed SHA 536fe1a3b0 behind HEAD e100b49dea (by 2 commits), but served content matches HEAD — deploy lag on non-served/low-value commits · repo=rtynbirf/rtynbirf.github.io · branch=main · deployed_sha=536fe1a3b058f30723e7347abb2fee8b64bc866e · head_sha=e100b49deaad0f340ba8d0a8fd8048da2e813235 · deploy_status=success · head_ahead_by=2 · probe numbers.json: MATCH · probe index.html: MATCH · probe svyaz/index.html: MATCH |

## karta-projection — UNKNOWN
_КАРТА: karta.json (nightly-производитель) → karta.md (человеческая проекция со штампом прогона); Pages runtime отсутствует по конструкции_
| звено | состояние | факты |
|---|---|---|
<<<<<<< Updated upstream
| producer_artifact (?) | **UNKNOWN** | artifact count field/regex not found · repo=rtynbirf/karta · branch=main · path=karta.json · ts=2026-12-22T13:00:42Z · age_hours=8.66 · live_public_repos=92 |
=======
| producer_artifact (?) | **UNKNOWN** | artifact count field/regex not found · repo=rtynbirf/karta · branch=main · path=karta.json · ts=2026-12-22T13:00:42Z · age_hours=12.2 · live_public_repos=92 |
>>>>>>> Stashed changes
| projection_stamp (OK) | **INTACT** | projection stamp matches producer run · repo=rtynbirf/karta · branch=main · path=karta.md · stamp=2026-12-22T13:00:42Z · delta_hours=0.0 |
| runtime_deploy (—) | **NOT_APPLICABLE** | no published runtime for this chain (by construction) |

