# СВЯЗЬ-СТРАЖ · состояние цепей 2026-12-20T18:48:09Z

Вердикт: **BROKEN** · chain_ok = **False** · watch HEAD `af1805a0f0f9f8043fd7af4ba4af09814ef9b80d`

## singulyar-site — INTACT
_СИНГУЛЯР: data/versions.json (производитель, ветка rumu) → сайт (приложение) → Pages runtime_
| звено | состояние | факты |
|---|---|---|
| producer_artifact (OK) | **INTACT** | artifact fresh and consistent · repo=rtynbirf/singulyar · branch=rumu · path=data/versions.json · ts=2026-12-12T10:18:10Z · age_hours=200.5 |
| consumer_reference (OK) | **INTACT** | 'versions.json' referenced by index.html · repo=rtynbirf/singulyar · branch=rumu · must_contain=versions.json |
| runtime_deploy (OK) | **INTACT** | deployed commit == source branch HEAD, deploy success · repo=rtynbirf/singulyar · branch=rumu · deployed_sha=af8148f2fa07f5f6e5983ccecdf88935beb21f17 · head_sha=af8148f2fa07f5f6e5983ccecdf88935beb21f17 · deploy_status=success |

## homepage-counters — BROKEN
_Корневой сайт: numbers.json (wave3-numbers, продюсер) → приложение (потребитель) → Pages runtime_
| звено | состояние | факты |
|---|---|---|
| producer_artifact (РАЗРЫВ) | **BROKEN** | count mismatch: artifact says 91, live API says 92 · repo=rtynbirf/rtynbirf.github.io · branch=main · path=numbers.json · ts=2026-12-15T09:39:20Z · age_hours=129.15 · live_public_repos=92 · artifact_count=91 |
| consumer_reference (OK) | **INTACT** | 'numbers.json' referenced by index.html · repo=rtynbirf/rtynbirf.github.io · branch=main · must_contain=numbers.json |
| runtime_deploy (ЖЁЛТ) | **DEGRADED** | deployed SHA cee3120c3d behind HEAD 9123fd3f5a (by 2 commits), but served content matches HEAD — deploy lag on non-served/low-value commits · repo=rtynbirf/rtynbirf.github.io · branch=main · deployed_sha=cee3120c3dfbfc164708c3316430cf9b85db6bd9 · head_sha=9123fd3f5a2ce0c5261cbf994706803dfad1a550 · deploy_status=success · head_ahead_by=2 · probe numbers.json: MATCH · probe index.html: MATCH · probe svyaz/index.html: MATCH |

## karta-projection — UNKNOWN
_КАРТА: karta.json (nightly-производитель) → karta.md (человеческая проекция со штампом прогона); Pages runtime отсутствует по конструкции_
| звено | состояние | факты |
|---|---|---|
| producer_artifact (?) | **UNKNOWN** | artifact count field/regex not found · repo=rtynbirf/karta · branch=main · path=karta.json · ts=2026-12-20T11:14:45Z · age_hours=7.56 · live_public_repos=92 |
| projection_stamp (OK) | **INTACT** | projection stamp matches producer run · repo=rtynbirf/karta · branch=main · path=karta.md · stamp=2026-12-20T11:14:45Z · delta_hours=0.0 |
| runtime_deploy (—) | **NOT_APPLICABLE** | no published runtime for this chain (by construction) |

