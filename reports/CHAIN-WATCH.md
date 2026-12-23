# СВЯЗЬ-СТРАЖ · состояние цепей 2026-12-23T19:16:36Z

Вердикт: **STALE** · chain_ok = **False** · watch HEAD `a813815681f5c56d1a7f50deb54b6cb0e5020286`

## singulyar-site — DEGRADED
_СИНГУЛЯР: data/versions.json (производитель, ветка rumu) → сайт (приложение) → Pages runtime_
| звено | состояние | факты |
|---|---|---|
| producer_artifact (OK) | **INTACT** | artifact fresh and consistent · repo=rtynbirf/singulyar · branch=rumu · path=data/versions.json · ts=2026-12-12T10:18:10Z · age_hours=272.97 |
| consumer_reference (OK) | **INTACT** | 'versions.json' referenced by index.html · repo=rtynbirf/singulyar · branch=rumu · must_contain=versions.json |
| runtime_deploy (ЖЁЛТ) | **DEGRADED** | deployed SHA f40f65c135 behind HEAD 7aeeecc811 (by 38 commits), but served content matches HEAD — deploy lag on non-served/low-value commits · repo=rtynbirf/singulyar · branch=rumu · deployed_sha=f40f65c135be09dadd4ca2e9f9c6793a8876cbca · head_sha=7aeeecc811cdd7b06eff6fe94c387031ed1280b1 · deploy_status=success · head_ahead_by=38 · probe data/versions.json: MATCH |

## homepage-counters — STALE
_Корневой сайт: numbers.json (wave3-numbers, продюсер) → приложение (потребитель) → Pages runtime_
| звено | состояние | факты |
|---|---|---|
| producer_artifact (ПРОТУХЛО) | **STALE** | producer data is 201.6h old (limit 168h) · repo=rtynbirf/rtynbirf.github.io · branch=main · path=numbers.json · ts=2026-12-15T09:39:20Z · age_hours=201.62 |
| consumer_reference (OK) | **INTACT** | 'numbers.json' referenced by index.html · repo=rtynbirf/rtynbirf.github.io · branch=main · must_contain=numbers.json |
| runtime_deploy (ЖЁЛТ) | **DEGRADED** | deployed SHA 5ec1a9a9f0 behind HEAD 9652a466b6 (by 2 commits), but served content matches HEAD — deploy lag on non-served/low-value commits · repo=rtynbirf/rtynbirf.github.io · branch=main · deployed_sha=5ec1a9a9f03c07669ee5e64c597d0739ffc0eb3e · head_sha=9652a466b64d52838aca3d1a8684c9b3c93f37ca · deploy_status=success · head_ahead_by=2 · probe numbers.json: MATCH · probe index.html: MATCH · probe svyaz/index.html: MATCH |

## karta-projection — UNKNOWN
_КАРТА: karta.json (nightly-производитель) → karta.md (человеческая проекция со штампом прогона); Pages runtime отсутствует по конструкции_
| звено | состояние | факты |
|---|---|---|
| producer_artifact (?) | **UNKNOWN** | artifact count field/regex not found · repo=rtynbirf/karta · branch=main · path=karta.json · ts=2026-12-23T12:44:39Z · age_hours=6.53 · live_public_repos=92 |
| projection_stamp (OK) | **INTACT** | projection stamp matches producer run · repo=rtynbirf/karta · branch=main · path=karta.md · stamp=2026-12-23T12:44:39Z · delta_hours=0.0 |
| runtime_deploy (—) | **NOT_APPLICABLE** | no published runtime for this chain (by construction) |

