# СВЯЗЬ-СТРАЖ · состояние цепей 2026-12-16T20:05:09Z

Вердикт: **BROKEN** · chain_ok = **False** · watch HEAD `27f557f66223e98a35f279e50934c6cc89424776`

## singulyar-site — BROKEN
_СИНГУЛЯР: data/versions.json (производитель, ветка rumu) → сайт (приложение) → Pages runtime_
| звено | состояние | факты |
|---|---|---|
| producer_artifact (OK) | **INTACT** | artifact fresh and consistent · repo=rtynbirf/singulyar · branch=rumu · path=data/versions.json · ts=2026-12-12T10:18:10Z · age_hours=105.78 |
| consumer_reference (OK) | **INTACT** | 'versions.json' referenced by index.html · repo=rtynbirf/singulyar · branch=rumu · must_contain=versions.json |
| runtime_deploy (РАЗРЫВ) | **BROKEN** | latest deployment status = waiting · repo=rtynbirf/singulyar · branch=rumu · deployed_sha=301bd8fc5ee1cc10833603d0bb88280fac4c43d9 · deploy_status=waiting |

## homepage-counters — DEGRADED
_Корневой сайт: numbers.json (wave3-numbers, продюсер) → приложение (потребитель) → Pages runtime_
| звено | состояние | факты |
|---|---|---|
| producer_artifact (OK) | **INTACT** | count consistent with live API (91) · repo=rtynbirf/rtynbirf.github.io · branch=main · path=numbers.json · ts=2026-12-15T09:39:20Z · age_hours=34.43 · live_public_repos=91 · artifact_count=91 |
| consumer_reference (OK) | **INTACT** | 'numbers.json' referenced by index.html · repo=rtynbirf/rtynbirf.github.io · branch=main · must_contain=numbers.json |
| runtime_deploy (ЖЁЛТ) | **DEGRADED** | deployed SHA 1d42553528 behind HEAD dfcc86235f (by 2 commits), but served content matches HEAD — deploy lag on non-served/low-value commits · repo=rtynbirf/rtynbirf.github.io · branch=main · deployed_sha=1d42553528359c2d98849bc2ff9841ebe76c149b · head_sha=dfcc86235ffc5874460f5e174771cc565014ec32 · deploy_status=success · head_ahead_by=2 · probe numbers.json: MATCH · probe index.html: MATCH · probe svyaz/index.html: MATCH |

## karta-projection — UNKNOWN
_КАРТА: karta.json (nightly-производитель) → karta.md (человеческая проекция со штампом прогона); Pages runtime отсутствует по конструкции_
| звено | состояние | факты |
|---|---|---|
| producer_artifact (?) | **UNKNOWN** | artifact count field/regex not found · repo=rtynbirf/karta · branch=main · path=karta.json · ts=2026-12-16T16:21:34Z · age_hours=3.73 · live_public_repos=91 |
| projection_stamp (OK) | **INTACT** | projection stamp matches producer run · repo=rtynbirf/karta · branch=main · path=karta.md · stamp=2026-12-16T16:21:34Z · delta_hours=0.0 |
| runtime_deploy (—) | **NOT_APPLICABLE** | no published runtime for this chain (by construction) |

