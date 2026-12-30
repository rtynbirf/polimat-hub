# СВЯЗЬ-СТРАЖ · состояние цепей 2026-12-30T02:58:47Z

Вердикт: **BROKEN** · chain_ok = **False** · watch HEAD `dfcd721fcae95e1a0eced4aa1804fbbdd505f255`

## singulyar-site — INTACT
_СИНГУЛЯР: data/versions.json (производитель, ветка rumu) → сайт (приложение) → Pages runtime_
| звено | состояние | факты |
|---|---|---|
| producer_artifact (OK) | **INTACT** | artifact fresh and consistent · repo=rtynbirf/singulyar · branch=rumu · path=data/versions.json · ts=2026-12-28T09:30:43Z · age_hours=41.47 |
| consumer_reference (OK) | **INTACT** | 'versions.json' referenced by index.html · repo=rtynbirf/singulyar · branch=rumu · must_contain=versions.json |
| runtime_deploy (OK) | **INTACT** | deployed commit == source branch HEAD, deploy success · repo=rtynbirf/singulyar · branch=rumu · deployed_sha=1edd1ccad31fbde654446f9ee254b5e63fb717b9 · head_sha=1edd1ccad31fbde654446f9ee254b5e63fb717b9 · deploy_status=success |

## homepage-counters — BROKEN
_Корневой сайт: numbers.json (wave3-numbers, продюсер) → приложение (потребитель) → Pages runtime_
| звено | состояние | факты |
|---|---|---|
| producer_artifact (РАЗРЫВ) | **BROKEN** | count mismatch: artifact says 93, live API says 95 · repo=rtynbirf/rtynbirf.github.io · branch=main · path=numbers.json · ts=2026-12-28T08:26:01Z · age_hours=42.54 · live_public_repos=95 · artifact_count=93 |
| consumer_reference (OK) | **INTACT** | 'numbers.json' referenced by index.html · repo=rtynbirf/rtynbirf.github.io · branch=main · must_contain=numbers.json |
| runtime_deploy (ЖЁЛТ) | **DEGRADED** | deployed SHA b3b6bafb84 behind HEAD f7a17d96a8 (by 2 commits), but served content matches HEAD — deploy lag on non-served/low-value commits · repo=rtynbirf/rtynbirf.github.io · branch=main · deployed_sha=b3b6bafb84526073481f1242c33ffc52dd66ec11 · head_sha=f7a17d96a8f556dd0b848082f28c43d4a6c129e2 · deploy_status=success · head_ahead_by=2 · probe numbers.json: MATCH · probe index.html: MATCH · probe svyaz/index.html: MATCH |

## karta-projection — UNKNOWN
_КАРТА: karta.json (nightly-производитель) → karta.md (человеческая проекция со штампом прогона); Pages runtime отсутствует по конструкции_
| звено | состояние | факты |
|---|---|---|
| producer_artifact (?) | **UNKNOWN** | artifact count field/regex not found · repo=rtynbirf/karta · branch=main · path=karta.json · ts=2026-12-29T14:01:22Z · age_hours=12.96 · live_public_repos=95 |
| projection_stamp (OK) | **INTACT** | projection stamp matches producer run · repo=rtynbirf/karta · branch=main · path=karta.md · stamp=2026-12-29T14:01:22Z · delta_hours=0.0 |
| runtime_deploy (—) | **NOT_APPLICABLE** | no published runtime for this chain (by construction) |

