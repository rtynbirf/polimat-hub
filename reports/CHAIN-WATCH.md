# СВЯЗЬ-СТРАЖ · состояние цепей 2027-01-02T15:48:05Z

Вердикт: **BROKEN** · chain_ok = **False** · watch HEAD `30728e025195db2732b7ee3403605b626f38eccf`

## singulyar-site — INTACT
_СИНГУЛЯР: data/versions.json (производитель, ветка rumu) → сайт (приложение) → Pages runtime_
| звено | состояние | факты |
|---|---|---|
| producer_artifact (OK) | **INTACT** | artifact fresh and consistent · repo=rtynbirf/singulyar · branch=rumu · path=data/versions.json · ts=2026-12-28T09:30:43Z · age_hours=126.29 |
| consumer_reference (OK) | **INTACT** | 'versions.json' referenced by index.html · repo=rtynbirf/singulyar · branch=rumu · must_contain=versions.json |
| runtime_deploy (OK) | **INTACT** | deployed commit == source branch HEAD, deploy success · repo=rtynbirf/singulyar · branch=rumu · deployed_sha=1edd1ccad31fbde654446f9ee254b5e63fb717b9 · head_sha=1edd1ccad31fbde654446f9ee254b5e63fb717b9 · deploy_status=success |

## homepage-counters — BROKEN
_Корневой сайт: numbers.json (wave3-numbers, продюсер) → приложение (потребитель) → Pages runtime_
| звено | состояние | факты |
|---|---|---|
| producer_artifact (РАЗРЫВ) | **BROKEN** | count mismatch: artifact says 95, live API says 96 · repo=rtynbirf/rtynbirf.github.io · branch=main · path=numbers.json · ts=2026-12-30T15:07:13Z · age_hours=72.68 · live_public_repos=96 · artifact_count=95 |
| consumer_reference (OK) | **INTACT** | 'numbers.json' referenced by index.html · repo=rtynbirf/rtynbirf.github.io · branch=main · must_contain=numbers.json |
| runtime_deploy (ЖЁЛТ) | **DEGRADED** | deployed SHA 2007a8ca60 behind HEAD 5fb4ff405b (by 2 commits), but served content matches HEAD — deploy lag on non-served/low-value commits · repo=rtynbirf/rtynbirf.github.io · branch=main · deployed_sha=2007a8ca60665f1e6c1a2bd77a0d50c94a92422a · head_sha=5fb4ff405b27c45233d2226f057e8144c1ff25d2 · deploy_status=success · head_ahead_by=2 · probe numbers.json: MATCH · probe index.html: MATCH · probe svyaz/index.html: MATCH |

## karta-projection — UNKNOWN
_КАРТА: karta.json (nightly-производитель) → karta.md (человеческая проекция со штампом прогона); Pages runtime отсутствует по конструкции_
| звено | состояние | факты |
|---|---|---|
| producer_artifact (?) | **UNKNOWN** | artifact count field/regex not found · repo=rtynbirf/karta · branch=main · path=karta.json · ts=2027-01-02T12:41:01Z · age_hours=3.12 · live_public_repos=96 |
| projection_stamp (OK) | **INTACT** | projection stamp matches producer run · repo=rtynbirf/karta · branch=main · path=karta.md · stamp=2027-01-02T12:41:01Z · delta_hours=0.0 |
| runtime_deploy (—) | **NOT_APPLICABLE** | no published runtime for this chain (by construction) |

