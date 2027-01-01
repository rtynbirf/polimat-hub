# СВЯЗЬ-СТРАЖ · состояние цепей 2027-01-01T07:36:17Z

Вердикт: **UNKNOWN** · chain_ok = **True** · watch HEAD `7412b3f2378d400c13069ee1793c7a0d219aec01`

## singulyar-site — INTACT
_СИНГУЛЯР: data/versions.json (производитель, ветка rumu) → сайт (приложение) → Pages runtime_
| звено | состояние | факты |
|---|---|---|
| producer_artifact (OK) | **INTACT** | artifact fresh and consistent · repo=rtynbirf/singulyar · branch=rumu · path=data/versions.json · ts=2026-12-28T09:30:43Z · age_hours=94.09 |
| consumer_reference (OK) | **INTACT** | 'versions.json' referenced by index.html · repo=rtynbirf/singulyar · branch=rumu · must_contain=versions.json |
| runtime_deploy (OK) | **INTACT** | deployed commit == source branch HEAD, deploy success · repo=rtynbirf/singulyar · branch=rumu · deployed_sha=1edd1ccad31fbde654446f9ee254b5e63fb717b9 · head_sha=1edd1ccad31fbde654446f9ee254b5e63fb717b9 · deploy_status=success |

## homepage-counters — DEGRADED
_Корневой сайт: numbers.json (wave3-numbers, продюсер) → приложение (потребитель) → Pages runtime_
| звено | состояние | факты |
|---|---|---|
| producer_artifact (OK) | **INTACT** | count consistent with live API (95) · repo=rtynbirf/rtynbirf.github.io · branch=main · path=numbers.json · ts=2026-12-30T15:07:13Z · age_hours=40.48 · live_public_repos=95 · artifact_count=95 |
| consumer_reference (OK) | **INTACT** | 'numbers.json' referenced by index.html · repo=rtynbirf/rtynbirf.github.io · branch=main · must_contain=numbers.json |
| runtime_deploy (ЖЁЛТ) | **DEGRADED** | deployed SHA 8a00b4c55e behind HEAD 29e461a26b (by 2 commits), but served content matches HEAD — deploy lag on non-served/low-value commits · repo=rtynbirf/rtynbirf.github.io · branch=main · deployed_sha=8a00b4c55eb5640e42b7fe10297b4edc0338809f · head_sha=29e461a26b8188707dc2db098f6dda778cd75e85 · deploy_status=success · head_ahead_by=2 · probe numbers.json: MATCH · probe index.html: MATCH · probe svyaz/index.html: MATCH |

## karta-projection — UNKNOWN
_КАРТА: karta.json (nightly-производитель) → karta.md (человеческая проекция со штампом прогона); Pages runtime отсутствует по конструкции_
| звено | состояние | факты |
|---|---|---|
| producer_artifact (?) | **UNKNOWN** | artifact count field/regex not found · repo=rtynbirf/karta · branch=main · path=karta.json · ts=2026-12-31T13:31:26Z · age_hours=18.08 · live_public_repos=95 |
| projection_stamp (OK) | **INTACT** | projection stamp matches producer run · repo=rtynbirf/karta · branch=main · path=karta.md · stamp=2026-12-31T13:31:26Z · delta_hours=0.0 |
| runtime_deploy (—) | **NOT_APPLICABLE** | no published runtime for this chain (by construction) |

