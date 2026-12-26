# СВЯЗЬ-СТРАЖ · состояние цепей 2026-12-26T20:27:08Z

Вердикт: **STALE** · chain_ok = **False** · watch HEAD `e02e1daa5f120d39363a49ec52cc467e6625bd0a`

## singulyar-site — STALE
_СИНГУЛЯР: data/versions.json (производитель, ветка rumu) → сайт (приложение) → Pages runtime_
| звено | состояние | факты |
|---|---|---|
| producer_artifact (ПРОТУХЛО) | **STALE** | producer data is 346.1h old (limit 336h) · repo=rtynbirf/singulyar · branch=rumu · path=data/versions.json · ts=2026-12-12T10:18:10Z · age_hours=346.15 |
| consumer_reference (OK) | **INTACT** | 'versions.json' referenced by index.html · repo=rtynbirf/singulyar · branch=rumu · must_contain=versions.json |
| runtime_deploy (OK) | **INTACT** | deployed commit == source branch HEAD, deploy success · repo=rtynbirf/singulyar · branch=rumu · deployed_sha=4b9b98679763142ea54d6d301d2e0757726a0b53 · head_sha=4b9b98679763142ea54d6d301d2e0757726a0b53 · deploy_status=success |

## homepage-counters — STALE
_Корневой сайт: numbers.json (wave3-numbers, продюсер) → приложение (потребитель) → Pages runtime_
| звено | состояние | факты |
|---|---|---|
| producer_artifact (ПРОТУХЛО) | **STALE** | producer data is 274.8h old (limit 168h) · repo=rtynbirf/rtynbirf.github.io · branch=main · path=numbers.json · ts=2026-12-15T09:39:20Z · age_hours=274.79 |
| consumer_reference (OK) | **INTACT** | 'numbers.json' referenced by index.html · repo=rtynbirf/rtynbirf.github.io · branch=main · must_contain=numbers.json |
| runtime_deploy (ЖЁЛТ) | **DEGRADED** | deployed SHA 12479d6117 behind HEAD 3fbc836104 (by 2 commits), but served content matches HEAD — deploy lag on non-served/low-value commits · repo=rtynbirf/rtynbirf.github.io · branch=main · deployed_sha=12479d61174b08bf893bcb760693a4034ac46a08 · head_sha=3fbc8361048e52dd7a89b3eb9889f6db7bc97991 · deploy_status=success · head_ahead_by=2 · probe numbers.json: MATCH · probe index.html: MATCH · probe svyaz/index.html: MATCH |

## karta-projection — UNKNOWN
_КАРТА: karta.json (nightly-производитель) → karta.md (человеческая проекция со штампом прогона); Pages runtime отсутствует по конструкции_
| звено | состояние | факты |
|---|---|---|
| producer_artifact (?) | **UNKNOWN** | artifact count field/regex not found · repo=rtynbirf/karta · branch=main · path=karta.json · ts=2026-12-26T11:59:19Z · age_hours=8.46 · live_public_repos=92 |
| projection_stamp (OK) | **INTACT** | projection stamp matches producer run · repo=rtynbirf/karta · branch=main · path=karta.md · stamp=2026-12-26T11:59:19Z · delta_hours=0.0 |
| runtime_deploy (—) | **NOT_APPLICABLE** | no published runtime for this chain (by construction) |

