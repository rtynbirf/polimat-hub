# СВЯЗЬ-СТРАЖ · состояние цепей 2026-12-19T14:36:20Z

Вердикт: **UNKNOWN** · chain_ok = **True** · watch HEAD `81c61709acd1c1b5009be6685262ea112fe954dc`

## singulyar-site — DEGRADED
_СИНГУЛЯР: data/versions.json (производитель, ветка rumu) → сайт (приложение) → Pages runtime_
| звено | состояние | факты |
|---|---|---|
| producer_artifact (OK) | **INTACT** | artifact fresh and consistent · repo=rtynbirf/singulyar · branch=rumu · path=data/versions.json · ts=2026-12-12T10:18:10Z · age_hours=172.3 |
| consumer_reference (OK) | **INTACT** | 'versions.json' referenced by index.html · repo=rtynbirf/singulyar · branch=rumu · must_contain=versions.json |
| runtime_deploy (ЖЁЛТ) | **DEGRADED** | deployed SHA bd41430a16 behind HEAD af8148f2fa (by 1 commits), but served content matches HEAD — deploy lag on non-served/low-value commits · repo=rtynbirf/singulyar · branch=rumu · deployed_sha=bd41430a16f6f303fcb794c03bc17fd3f6b0a516 · head_sha=af8148f2fa07f5f6e5983ccecdf88935beb21f17 · deploy_status=success · head_ahead_by=1 · probe data/versions.json: MATCH |

## homepage-counters — DEGRADED
_Корневой сайт: numbers.json (wave3-numbers, продюсер) → приложение (потребитель) → Pages runtime_
| звено | состояние | факты |
|---|---|---|
| producer_artifact (OK) | **INTACT** | count consistent with live API (91) · repo=rtynbirf/rtynbirf.github.io · branch=main · path=numbers.json · ts=2026-12-15T09:39:20Z · age_hours=100.95 · live_public_repos=91 · artifact_count=91 |
| consumer_reference (OK) | **INTACT** | 'numbers.json' referenced by index.html · repo=rtynbirf/rtynbirf.github.io · branch=main · must_contain=numbers.json |
| runtime_deploy (ЖЁЛТ) | **DEGRADED** | deployed SHA 625fb1cd52 behind HEAD a53b12885c (by 2 commits), but served content matches HEAD — deploy lag on non-served/low-value commits · repo=rtynbirf/rtynbirf.github.io · branch=main · deployed_sha=625fb1cd525f55a53e9c195261beb663c01fadf0 · head_sha=a53b12885cbc93c8deafaf7520e78e62c46d022f · deploy_status=success · head_ahead_by=2 · probe numbers.json: MATCH · probe index.html: MATCH · probe svyaz/index.html: MATCH |

## karta-projection — UNKNOWN
_КАРТА: karta.json (nightly-производитель) → karta.md (человеческая проекция со штампом прогона); Pages runtime отсутствует по конструкции_
| звено | состояние | факты |
|---|---|---|
| producer_artifact (?) | **UNKNOWN** | artifact count field/regex not found · repo=rtynbirf/karta · branch=main · path=karta.json · ts=2026-12-19T11:04:46Z · age_hours=3.53 · live_public_repos=91 |
| projection_stamp (OK) | **INTACT** | projection stamp matches producer run · repo=rtynbirf/karta · branch=main · path=karta.md · stamp=2026-12-19T11:04:46Z · delta_hours=0.0 |
| runtime_deploy (—) | **NOT_APPLICABLE** | no published runtime for this chain (by construction) |

