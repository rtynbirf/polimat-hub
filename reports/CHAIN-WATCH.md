# СВЯЗЬ-СТРАЖ · состояние цепей 2026-12-15T09:48:08Z

Вердикт: **BROKEN** · chain_ok = **False** · watch HEAD `990c7d9ee9b1f79ecc9bc8e321003ea91524c439`

## singulyar-site — DEGRADED
_СИНГУЛЯР: data/versions.json (производитель, ветка rumu) → сайт (приложение) → Pages runtime_
| звено | состояние | факты |
|---|---|---|
| producer_artifact (OK) | **INTACT** | artifact fresh and consistent · repo=rtynbirf/singulyar · branch=rumu · path=data/versions.json · ts=2026-12-12T10:18:10Z · age_hours=71.5 |
| consumer_reference (OK) | **INTACT** | 'versions.json' referenced by index.html · repo=rtynbirf/singulyar · branch=rumu · must_contain=versions.json |
| runtime_deploy (ЖЁЛТ) | **DEGRADED** | deployed SHA 18bf4b542a behind HEAD bbeda32aa2 (by 1 commits), but served content matches HEAD — deploy lag on non-served/low-value commits · repo=rtynbirf/singulyar · branch=rumu · deployed_sha=18bf4b542a8874855a1aae8540248c7aae3106f2 · head_sha=bbeda32aa271c6eb517ebe76a4e7867e5bfa2cfb · deploy_status=success · head_ahead_by=1 · probe data/versions.json: MATCH |

## homepage-counters — BROKEN
_Корневой сайт: numbers.json (wave3-numbers, продюсер) → приложение (потребитель) → Pages runtime_
| звено | состояние | факты |
|---|---|---|
| producer_artifact (OK) | **INTACT** | count consistent with live API (91) · repo=rtynbirf/rtynbirf.github.io · branch=main · path=numbers.json · ts=2026-12-15T09:39:20Z · age_hours=0.15 · live_public_repos=91 · artifact_count=91 |
| consumer_reference (OK) | **INTACT** | 'numbers.json' referenced by index.html · repo=rtynbirf/rtynbirf.github.io · branch=main · must_contain=numbers.json |
| runtime_deploy (РАЗРЫВ) | **BROKEN** | published runtime diverges from HEAD content: numbers.json · repo=rtynbirf/rtynbirf.github.io · branch=main · deployed_sha=69e9fbb829468c998166a92b437c2510033957a2 · head_sha=eed7a73758c9424fdb3439253cec702ce01ccaf7 · deploy_status=success · probe numbers.json: MISMATCH · probe index.html: MATCH · probe svyaz/index.html: MATCH |

## karta-projection — INTACT
_КАРТА: karta.json (nightly-производитель) → karta.md (человеческая проекция со штампом прогона); Pages runtime отсутствует по конструкции_
| звено | состояние | факты |
|---|---|---|
| producer_artifact (OK) | **INTACT** | count consistent with live API (91) · repo=rtynbirf/karta · branch=main · path=karta.json · ts=2026-12-15T09:45:42Z · age_hours=0.04 · live_public_repos=91 · artifact_count=91 |
| projection_stamp (OK) | **INTACT** | projection stamp matches producer run · repo=rtynbirf/karta · branch=main · path=karta.md · stamp=2026-12-15T09:45:42Z · delta_hours=0.0 |
| runtime_deploy (—) | **NOT_APPLICABLE** | no published runtime for this chain (by construction) |

