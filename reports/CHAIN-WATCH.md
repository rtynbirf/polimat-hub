# СВЯЗЬ-СТРАЖ · состояние цепей 2026-12-22T16:08:08Z

Вердикт: **STALE** · chain_ok = **False** · watch HEAD `23951d3e5cb2c31a24b591115d4464953e1c7c59`

## singulyar-site — INTACT
_СИНГУЛЯР: data/versions.json (производитель, ветка rumu) → сайт (приложение) → Pages runtime_
| звено | состояние | факты |
|---|---|---|
| producer_artifact (OK) | **INTACT** | artifact fresh and consistent · repo=rtynbirf/singulyar · branch=rumu · path=data/versions.json · ts=2026-12-12T10:18:10Z · age_hours=245.83 |
| consumer_reference (OK) | **INTACT** | 'versions.json' referenced by index.html · repo=rtynbirf/singulyar · branch=rumu · must_contain=versions.json |
| runtime_deploy (OK) | **INTACT** | deployed commit == source branch HEAD, deploy success · repo=rtynbirf/singulyar · branch=rumu · deployed_sha=97bccb8faa60e6dfaed286bbf7dc6e82e417eb69 · head_sha=97bccb8faa60e6dfaed286bbf7dc6e82e417eb69 · deploy_status=success |

## homepage-counters — STALE
_Корневой сайт: numbers.json (wave3-numbers, продюсер) → приложение (потребитель) → Pages runtime_
| звено | состояние | факты |
|---|---|---|
| producer_artifact (ПРОТУХЛО) | **STALE** | producer data is 174.5h old (limit 168h) · repo=rtynbirf/rtynbirf.github.io · branch=main · path=numbers.json · ts=2026-12-15T09:39:20Z · age_hours=174.48 |
| consumer_reference (OK) | **INTACT** | 'numbers.json' referenced by index.html · repo=rtynbirf/rtynbirf.github.io · branch=main · must_contain=numbers.json |
| runtime_deploy (ЖЁЛТ) | **DEGRADED** | deployed SHA 8bbcb06675 behind HEAD 995d1e23e3 (by 2 commits), but served content matches HEAD — deploy lag on non-served/low-value commits · repo=rtynbirf/rtynbirf.github.io · branch=main · deployed_sha=8bbcb0667517e6d2029930bdca8d57ee8f034d4a · head_sha=995d1e23e38b7e1d538d2c9410d6f07e6dc71e12 · deploy_status=success · head_ahead_by=2 · probe numbers.json: MATCH · probe index.html: MATCH · probe svyaz/index.html: MATCH |

## karta-projection — UNKNOWN
_КАРТА: karta.json (nightly-производитель) → karta.md (человеческая проекция со штампом прогона); Pages runtime отсутствует по конструкции_
| звено | состояние | факты |
|---|---|---|
| producer_artifact (?) | **UNKNOWN** | artifact count field/regex not found · repo=rtynbirf/karta · branch=main · path=karta.json · ts=2026-12-22T13:00:42Z · age_hours=3.12 · live_public_repos=92 |
| projection_stamp (OK) | **INTACT** | projection stamp matches producer run · repo=rtynbirf/karta · branch=main · path=karta.md · stamp=2026-12-22T13:00:42Z · delta_hours=0.0 |
| runtime_deploy (—) | **NOT_APPLICABLE** | no published runtime for this chain (by construction) |

