# СВЯЗЬ-СТРАЖ · состояние цепей 2026-12-24T23:13:54Z

Вердикт: **STALE** · chain_ok = **False** · watch HEAD `98b0d143b810d91ba6f19e2035111aef7f003a0c`

## singulyar-site — DEGRADED
_СИНГУЛЯР: data/versions.json (производитель, ветка rumu) → сайт (приложение) → Pages runtime_
| звено | состояние | факты |
|---|---|---|
| producer_artifact (OK) | **INTACT** | artifact fresh and consistent · repo=rtynbirf/singulyar · branch=rumu · path=data/versions.json · ts=2026-12-12T10:18:10Z · age_hours=300.93 |
| consumer_reference (OK) | **INTACT** | 'versions.json' referenced by index.html · repo=rtynbirf/singulyar · branch=rumu · must_contain=versions.json |
| runtime_deploy (ЖЁЛТ) | **DEGRADED** | deployed SHA f40f65c135 behind HEAD 2182bc966f (by 59 commits), but served content matches HEAD — deploy lag on non-served/low-value commits · repo=rtynbirf/singulyar · branch=rumu · deployed_sha=f40f65c135be09dadd4ca2e9f9c6793a8876cbca · head_sha=2182bc966f42d453ce902a223581252071dccebc · deploy_status=success · head_ahead_by=59 · probe data/versions.json: MATCH |

## homepage-counters — STALE
_Корневой сайт: numbers.json (wave3-numbers, продюсер) → приложение (потребитель) → Pages runtime_
| звено | состояние | факты |
|---|---|---|
| producer_artifact (ПРОТУХЛО) | **STALE** | producer data is 229.6h old (limit 168h) · repo=rtynbirf/rtynbirf.github.io · branch=main · path=numbers.json · ts=2026-12-15T09:39:20Z · age_hours=229.58 |
| consumer_reference (OK) | **INTACT** | 'numbers.json' referenced by index.html · repo=rtynbirf/rtynbirf.github.io · branch=main · must_contain=numbers.json |
| runtime_deploy (ЖЁЛТ) | **DEGRADED** | deployed SHA 1dde926716 behind HEAD b684496583 (by 2 commits), but served content matches HEAD — deploy lag on non-served/low-value commits · repo=rtynbirf/rtynbirf.github.io · branch=main · deployed_sha=1dde92671602a9ce9d1d8411ba05b6afe643512a · head_sha=b684496583cb173eb03ecdcf9437e128483e8cf0 · deploy_status=success · head_ahead_by=2 · probe numbers.json: MATCH · probe index.html: MATCH · probe svyaz/index.html: MATCH |

## karta-projection — UNKNOWN
_КАРТА: karta.json (nightly-производитель) → karta.md (человеческая проекция со штампом прогона); Pages runtime отсутствует по конструкции_
| звено | состояние | факты |
|---|---|---|
| producer_artifact (?) | **UNKNOWN** | artifact count field/regex not found · repo=rtynbirf/karta · branch=main · path=karta.json · ts=2026-12-24T12:51:21Z · age_hours=10.38 · live_public_repos=92 |
| projection_stamp (OK) | **INTACT** | projection stamp matches producer run · repo=rtynbirf/karta · branch=main · path=karta.md · stamp=2026-12-24T12:51:21Z · delta_hours=0.0 |
| runtime_deploy (—) | **NOT_APPLICABLE** | no published runtime for this chain (by construction) |

