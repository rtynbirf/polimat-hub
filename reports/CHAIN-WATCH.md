# СВЯЗЬ-СТРАЖ · состояние цепей 2026-12-09T14:57:30Z

Вердикт: **BROKEN** · chain_ok = **False** · watch HEAD `30b6961b1636e14700b687ba11817827406e5068`

## singulyar-site — INTACT
_СИНГУЛЯР: data/versions.json (производитель, ветка rumu) → сайт (приложение) → Pages runtime_
| звено | состояние | факты |
|---|---|---|
| producer_artifact (OK) | **INTACT** | artifact fresh and consistent · repo=rtynbirf/singulyar · branch=rumu · path=data/versions.json · ts=2026-12-08T20:59:38Z · age_hours=17.96 |
| consumer_reference (OK) | **INTACT** | 'versions.json' referenced by index.html · repo=rtynbirf/singulyar · branch=rumu · must_contain=versions.json |
| runtime_deploy (OK) | **INTACT** | deployed commit == source branch HEAD, deploy success · repo=rtynbirf/singulyar · branch=rumu · deployed_sha=249ead26ebb9ed847302977621712c7a53e92625 · head_sha=249ead26ebb9ed847302977621712c7a53e92625 · deploy_status=success |

## homepage-counters — BROKEN
_Корневой сайт: numbers.json (wave3-numbers, продюсер) → приложение (потребитель) → Pages runtime_
| звено | состояние | факты |
|---|---|---|
| producer_artifact (OK) | **INTACT** | count consistent with live API (91) · repo=rtynbirf/rtynbirf.github.io · branch=main · path=numbers.json · ts=2026-12-06T19:32:40Z · age_hours=67.41 · live_public_repos=91 · artifact_count=91 |
| consumer_reference (РАЗРЫВ) | **BROKEN** | orphan producer: no file among ['index.html', 'llms.txt', 'sw.js', 'hologram.json'] references 'numbers.json' — производитель пишет данные, приложение их не читает · repo=rtynbirf/rtynbirf.github.io · branch=main · must_contain=numbers.json |
| runtime_deploy (ЖЁЛТ) | **DEGRADED** | deployed SHA b0eaaa180d behind HEAD fc2c1d101a (by 2 commits), but served content matches HEAD — deploy lag on non-served/low-value commits · repo=rtynbirf/rtynbirf.github.io · branch=main · deployed_sha=b0eaaa180dfd3c59c97e128b3773b37abe45867b · head_sha=fc2c1d101aafd40b6d3a4ad611f7202b598de31d · deploy_status=success · head_ahead_by=2 · probe numbers.json: MATCH · probe index.html: MATCH |

## karta-projection — STALE
_КАРТА: karta.json (nightly-производитель) → karta.md (человеческая проекция со штампом прогона); Pages runtime отсутствует по конструкции_
| звено | состояние | факты |
|---|---|---|
| producer_artifact (OK) | **INTACT** | count consistent with live API (91) · repo=rtynbirf/karta · branch=main · path=karta.json · ts=2026-12-08T17:14:35Z · age_hours=21.71 · live_public_repos=91 · artifact_count=91 |
| projection_stamp (ПРОТУХЛО) | **STALE** | projection stamp 2026-11-29T12:08:57Z is behind producer run 2026-12-08T17:14:35Z by 221.1h · repo=rtynbirf/karta · branch=main · path=karta.md · stamp=2026-11-29T12:08:57Z · delta_hours=221.09 |
| runtime_deploy (—) | **NOT_APPLICABLE** | no published runtime for this chain (by construction) |

