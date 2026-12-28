# СВЯЗЬ-СТРАЖ · состояние цепей 2026-12-28T08:27:52Z

Вердикт: **STALE** · chain_ok = **False** · watch HEAD `926c0ff4c32dac27ea8f9b406d06ac77c96c65ac`

## singulyar-site — STALE
_СИНГУЛЯР: data/versions.json (производитель, ветка rumu) → сайт (приложение) → Pages runtime_
| звено | состояние | факты |
|---|---|---|
| producer_artifact (ПРОТУХЛО) | **STALE** | producer data is 382.2h old (limit 336h) · repo=rtynbirf/singulyar · branch=rumu · path=data/versions.json · ts=2026-12-12T10:18:10Z · age_hours=382.16 |
| consumer_reference (OK) | **INTACT** | 'versions.json' referenced by index.html · repo=rtynbirf/singulyar · branch=rumu · must_contain=versions.json |
| runtime_deploy (OK) | **INTACT** | deployed commit == source branch HEAD, deploy success · repo=rtynbirf/singulyar · branch=rumu · deployed_sha=dc8faf61caf276b917866e1cecabaf63c60935ac · head_sha=dc8faf61caf276b917866e1cecabaf63c60935ac · deploy_status=success |

## homepage-counters — INTACT
_Корневой сайт: numbers.json (wave3-numbers, продюсер) → приложение (потребитель) → Pages runtime_
| звено | состояние | факты |
|---|---|---|
| producer_artifact (OK) | **INTACT** | count consistent with live API (93) · repo=rtynbirf/rtynbirf.github.io · branch=main · path=numbers.json · ts=2026-12-28T08:26:01Z · age_hours=0.03 · live_public_repos=93 · artifact_count=93 |
| consumer_reference (OK) | **INTACT** | 'numbers.json' referenced by index.html · repo=rtynbirf/rtynbirf.github.io · branch=main · must_contain=numbers.json |
| runtime_deploy (OK) | **INTACT** | deployed commit == source branch HEAD, deploy success · repo=rtynbirf/rtynbirf.github.io · branch=main · deployed_sha=cd102373a434421d9662e78e4f66dff32067ec63 · head_sha=cd102373a434421d9662e78e4f66dff32067ec63 · deploy_status=success |

## karta-projection — UNKNOWN
_КАРТА: karta.json (nightly-производитель) → karta.md (человеческая проекция со штампом прогона); Pages runtime отсутствует по конструкции_
| звено | состояние | факты |
|---|---|---|
| producer_artifact (?) | **UNKNOWN** | artifact count field/regex not found · repo=rtynbirf/karta · branch=main · path=karta.json · ts=2026-12-27T12:10:33Z · age_hours=20.29 · live_public_repos=93 |
| projection_stamp (OK) | **INTACT** | projection stamp matches producer run · repo=rtynbirf/karta · branch=main · path=karta.md · stamp=2026-12-27T12:10:33Z · delta_hours=0.0 |
| runtime_deploy (—) | **NOT_APPLICABLE** | no published runtime for this chain (by construction) |

