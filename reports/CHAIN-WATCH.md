# СВЯЗЬ-СТРАЖ · состояние цепей 2026-12-20T23:49:19Z

Вердикт: **BROKEN** · chain_ok = **False** · watch HEAD `99ff3318cbe6abdc86e5d5c540b72f0229811425`

## singulyar-site — INTACT
_СИНГУЛЯР: data/versions.json (производитель, ветка rumu) → сайт (приложение) → Pages runtime_
| звено | состояние | факты |
|---|---|---|
| producer_artifact (OK) | **INTACT** | artifact fresh and consistent · repo=rtynbirf/singulyar · branch=rumu · path=data/versions.json · ts=2026-12-12T10:18:10Z · age_hours=205.52 |
| consumer_reference (OK) | **INTACT** | 'versions.json' referenced by index.html · repo=rtynbirf/singulyar · branch=rumu · must_contain=versions.json |
| runtime_deploy (OK) | **INTACT** | deployed commit == source branch HEAD, deploy success · repo=rtynbirf/singulyar · branch=rumu · deployed_sha=af8148f2fa07f5f6e5983ccecdf88935beb21f17 · head_sha=af8148f2fa07f5f6e5983ccecdf88935beb21f17 · deploy_status=success |

## homepage-counters — BROKEN
_Корневой сайт: numbers.json (wave3-numbers, продюсер) → приложение (потребитель) → Pages runtime_
| звено | состояние | факты |
|---|---|---|
| producer_artifact (РАЗРЫВ) | **BROKEN** | count mismatch: artifact says 91, live API says 92 · repo=rtynbirf/rtynbirf.github.io · branch=main · path=numbers.json · ts=2026-12-15T09:39:20Z · age_hours=134.17 · live_public_repos=92 · artifact_count=91 |
| consumer_reference (OK) | **INTACT** | 'numbers.json' referenced by index.html · repo=rtynbirf/rtynbirf.github.io · branch=main · must_contain=numbers.json |
| runtime_deploy (ЖЁЛТ) | **DEGRADED** | deployed SHA be84c0127d behind HEAD 326a7d4fe9 (by 2 commits), but served content matches HEAD — deploy lag on non-served/low-value commits · repo=rtynbirf/rtynbirf.github.io · branch=main · deployed_sha=be84c0127d90a4a760bb0ca4ba329a83e09e65ed · head_sha=326a7d4fe9bdacd9313d002c4316d656cdcd310e · deploy_status=success · head_ahead_by=2 · probe numbers.json: MATCH · probe index.html: MATCH · probe svyaz/index.html: MATCH |

## karta-projection — UNKNOWN
_КАРТА: karta.json (nightly-производитель) → karta.md (человеческая проекция со штампом прогона); Pages runtime отсутствует по конструкции_
| звено | состояние | факты |
|---|---|---|
| producer_artifact (?) | **UNKNOWN** | artifact count field/regex not found · repo=rtynbirf/karta · branch=main · path=karta.json · ts=2026-12-20T11:14:45Z · age_hours=12.58 · live_public_repos=92 |
| projection_stamp (OK) | **INTACT** | projection stamp matches producer run · repo=rtynbirf/karta · branch=main · path=karta.md · stamp=2026-12-20T11:14:45Z · delta_hours=0.0 |
| runtime_deploy (—) | **NOT_APPLICABLE** | no published runtime for this chain (by construction) |

