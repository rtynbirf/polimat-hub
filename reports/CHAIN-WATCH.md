# СВЯЗЬ-СТРАЖ · состояние цепей 2026-12-11T15:44:30Z

Вердикт: **DEGRADED** · chain_ok = **True** · watch HEAD `bb1ba53060c0590a1bba0a6d9069cbd04bffc102`

## singulyar-site — INTACT
_СИНГУЛЯР: data/versions.json (производитель, ветка rumu) → сайт (приложение) → Pages runtime_
| звено | состояние | факты |
|---|---|---|
| producer_artifact (OK) | **INTACT** | artifact fresh and consistent · repo=rtynbirf/singulyar · branch=rumu · path=data/versions.json · ts=2026-12-11T09:01:06Z · age_hours=6.72 |
| consumer_reference (OK) | **INTACT** | 'versions.json' referenced by index.html · repo=rtynbirf/singulyar · branch=rumu · must_contain=versions.json |
| runtime_deploy (OK) | **INTACT** | deployed commit == source branch HEAD, deploy success · repo=rtynbirf/singulyar · branch=rumu · deployed_sha=a657a3c85a89cf87adf6c4f0f1dcf1d679eeed75 · head_sha=a657a3c85a89cf87adf6c4f0f1dcf1d679eeed75 · deploy_status=success |

## homepage-counters — DEGRADED
_Корневой сайт: numbers.json (wave3-numbers, продюсер) → приложение (потребитель) → Pages runtime_
| звено | состояние | факты |
|---|---|---|
| producer_artifact (OK) | **INTACT** | count consistent with live API (91) · repo=rtynbirf/rtynbirf.github.io · branch=main · path=numbers.json · ts=2026-12-06T19:32:40Z · age_hours=116.2 · live_public_repos=91 · artifact_count=91 |
| consumer_reference (OK) | **INTACT** | 'numbers.json' referenced by index.html · repo=rtynbirf/rtynbirf.github.io · branch=main · must_contain=numbers.json |
| runtime_deploy (ЖЁЛТ) | **DEGRADED** | deployed SHA 9091ea7133 behind HEAD 086199e177 (by 5 commits), but served content matches HEAD — deploy lag on non-served/low-value commits · repo=rtynbirf/rtynbirf.github.io · branch=main · deployed_sha=9091ea7133f3608f66aba8903b8f082e10b3cad1 · head_sha=086199e177c6764ad2858cf89ca1d7584637baa0 · deploy_status=success · head_ahead_by=5 · probe numbers.json: MATCH · probe index.html: MATCH · probe svyaz/index.html: MATCH |

## karta-projection — INTACT
_КАРТА: karta.json (nightly-производитель) → karta.md (человеческая проекция со штампом прогона); Pages runtime отсутствует по конструкции_
| звено | состояние | факты |
|---|---|---|
| producer_artifact (OK) | **INTACT** | count consistent with live API (91) · repo=rtynbirf/karta · branch=main · path=karta.json · ts=2026-12-10T21:26:51Z · age_hours=18.29 · live_public_repos=91 · artifact_count=91 |
| projection_stamp (OK) | **INTACT** | projection stamp matches producer run · repo=rtynbirf/karta · branch=main · path=karta.md · stamp=2026-12-10T21:26:51Z · delta_hours=0.0 |
| runtime_deploy (—) | **NOT_APPLICABLE** | no published runtime for this chain (by construction) |

