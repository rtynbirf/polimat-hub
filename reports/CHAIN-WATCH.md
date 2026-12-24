# СВЯЗЬ-СТРАЖ · состояние цепей 2026-12-24T00:45:44Z

Вердикт: **STALE** · chain_ok = **False** · watch HEAD `4c43cd6cb1f970df33b2093d108665f87aa5128e`

## singulyar-site — DEGRADED
_СИНГУЛЯР: data/versions.json (производитель, ветка rumu) → сайт (приложение) → Pages runtime_
| звено | состояние | факты |
|---|---|---|
| producer_artifact (OK) | **INTACT** | artifact fresh and consistent · repo=rtynbirf/singulyar · branch=rumu · path=data/versions.json · ts=2026-12-12T10:18:10Z · age_hours=278.46 |
| consumer_reference (OK) | **INTACT** | 'versions.json' referenced by index.html · repo=rtynbirf/singulyar · branch=rumu · must_contain=versions.json |
| runtime_deploy (ЖЁЛТ) | **DEGRADED** | deployed SHA f40f65c135 behind HEAD 2182bc966f (by 59 commits), but served content matches HEAD — deploy lag on non-served/low-value commits · repo=rtynbirf/singulyar · branch=rumu · deployed_sha=f40f65c135be09dadd4ca2e9f9c6793a8876cbca · head_sha=2182bc966f42d453ce902a223581252071dccebc · deploy_status=success · head_ahead_by=59 · probe data/versions.json: MATCH |

## homepage-counters — STALE
_Корневой сайт: numbers.json (wave3-numbers, продюсер) → приложение (потребитель) → Pages runtime_
| звено | состояние | факты |
|---|---|---|
| producer_artifact (ПРОТУХЛО) | **STALE** | producer data is 207.1h old (limit 168h) · repo=rtynbirf/rtynbirf.github.io · branch=main · path=numbers.json · ts=2026-12-15T09:39:20Z · age_hours=207.11 |
| consumer_reference (OK) | **INTACT** | 'numbers.json' referenced by index.html · repo=rtynbirf/rtynbirf.github.io · branch=main · must_contain=numbers.json |
| runtime_deploy (ЖЁЛТ) | **DEGRADED** | deployed SHA ec16c9f979 behind HEAD 91773674bf (by 2 commits), but served content matches HEAD — deploy lag on non-served/low-value commits · repo=rtynbirf/rtynbirf.github.io · branch=main · deployed_sha=ec16c9f979b6c465ceccaf0843102db90712bddd · head_sha=91773674bf9453e9397d04477004c424e4554cef · deploy_status=success · head_ahead_by=2 · probe numbers.json: MATCH · probe index.html: MATCH · probe svyaz/index.html: MATCH |

## karta-projection — UNKNOWN
_КАРТА: karta.json (nightly-производитель) → karta.md (человеческая проекция со штампом прогона); Pages runtime отсутствует по конструкции_
| звено | состояние | факты |
|---|---|---|
| producer_artifact (?) | **UNKNOWN** | artifact count field/regex not found · repo=rtynbirf/karta · branch=main · path=karta.json · ts=2026-12-23T12:44:39Z · age_hours=12.02 · live_public_repos=92 |
| projection_stamp (OK) | **INTACT** | projection stamp matches producer run · repo=rtynbirf/karta · branch=main · path=karta.md · stamp=2026-12-23T12:44:39Z · delta_hours=0.0 |
| runtime_deploy (—) | **NOT_APPLICABLE** | no published runtime for this chain (by construction) |

