<!--ФОРЖ:МУЗА:НАЧАЛО-->
<div align="center">
  <img src="https://cdn.jsdelivr.net/gh/rtynbirf/polimat-hub@main/repo-muse.svg" width="100%" alt="Муза polimat-hub: мастерская КЛЕЕ · ЛИНИЯ, кузня ПОЛИМАТ, раунд 12 · REVE=РЕВО" />
  <br/>
  <img src="https://cdn.jsdelivr.net/gh/rtynbirf/polimat-hub@main/forge-divider.svg" width="62%" alt="делитель мастерской КЛЕЕ · ЛИНИЯ" />
</div>
<!--ФОРЖ:МУЗА:КОНЕЦ-->

<!--ФОРЖ:ПАСПОРТ:НАЧАЛО-->
<div align="center">
  <img src="revo-page.svg" width="100%" alt="РЕВО-паспорт страницы polimat-hub №38 в каноне ORNAMENTAL MYTHO-REALISM: орнаментальная решётка, медальон-миф, строение файлов, лексикон — по фактическому контенту" />
</div>

| ФАЙЛОВ | ПАПОК | КОММИТОВ | ОБНОВЛЕНО | РЕЛИЗОВ |
|---:|---:|---:|---|---:|
| 277 | 28 | 234 | 2026-11-30 | 1 |
<!--ФОРЖ:ПАСПОРТ:КОНЕЦ-->

# polimat-hub

<div align="center">

<a href="https://github.com/rtynbirf/polimat-hub"><img src="banner.png" width="100%" alt="polimat-hub — штандарт мастерской в каноне ORNAMENTAL MYTHO-REALISM"></a>

</div>





# polimat-hub

<div align="center">

<a href="https://github.com/rtynbirf/polimat-hub"><img src="banner.png" width="100%" alt="polimat-hub — штандарт мастерской в каноне ORNAMENTAL MYTHO-REALISM"></a>

</div>





# polimat-hub

<p align="center"><img src="https://cdn.jsdelivr.net/gh/rtynbirf/polimat-hub@main/.github/social-preview.png" alt="polimat-hub" width="100%"></p>

<div align="center">
  <img src="https://cdn.jsdelivr.net/gh/rtynbirf/polimat-hub@main/banner.png" alt="polimat-hub — Штаб сверок мультиагента-архитектора" width="100%">
</div>







# Главная цель всего организма — P0

**Создать одно работающее Семантическое ядро текста:** смысл = Дисциплина мышления = культура = человек. Аккаунт из 91 репозитория — единый организм специализированных органов, соединённых ради этой цели; реорганизация, карта, SSOT и CI являются средствами, а не самостоятельной конечной целью.

[Каноническая миссия и иерархия D/U/R/P/A/N/H](https://github.com/rtynbirf/polymath-multiagent/blob/main/projects/USE/SEMANTIC_CORE_MISSION.md) · [Целевая архитектура всего организма](ARCHITECTURE-ACCOUNT-ORGANISM-v2.md) · [Матрица 91 органа](REPOSITORY-ROLE-MATRIX-2026-12-05.md)

**Singulyar — живая среда применения Semantic Core:** человек взаимодействует с реальными произведениями, языками, строками, синхроном, голосом, поиском, представлениями и принимает осмысленный выбор. Это не просто витрина или downstream-потребитель.

---

# POLIMAT-HUB · место сверок мультиагента

> «Найдёшь себе место для сверок, вклинишь своё для хранения» — мандат Хозяина, 2026-11-08.

ПОЛИМАТ — мультиагент-архитектор аккаунта `rtynbirf`. Этот репозиторий — его рабочее место:
сверки, пломбы, журнал операций, архитектура и инструменты на Python.

## Принципы (унаследованы от конституции аккаунта)

1. **Ничего не удалять без пломбы.** Каждый артефакт перед операцией — git-бандл + SHA256 в `polimat-vault`.
2. **Проверяй строкой, не смыслом.** Каждый статус подтверждается машинным выводом API, а не обещанием.
3. **UNKNOWN ≠ FALSE.** Непроверяемое помечается как непроверяемое.
4. **HYPOTHESIS → TASK GRAPH → EVIDENCE → ATTACK → UPDATE.** Цикл любой реорганизации.

## Структура

| Путь | Что это |
|---|---|
| `KOSSYAKI-2026-11-08.md` | **ЧИТАТЬ ПЕРВОМУ**: полный нумерованный список недоделок и косяков аккаунта + что исправлено; блоки Хозяина помечены |
| `ARCHITECTURE.md` | Целевая архитектура репозиториев аккаунта: кластеры, канон, правила |
| `ARCHITECTURE-ACCOUNT-ORGANISM-v2.md` | Целевая архитектура единого организма по срезу 91 репозитория (2026-12-05) |
| `REPOSITORY-ROLE-MATRIX-2026-12-05.md` | Поимённая матрица ролей и целевого положения всех 91 репозитория |
| `RESTRUCTURE-LOG.md` | Журнал операций реструктуризации с машинными свидетельствами |
| `tools/repo_inventory.py` | Полная опись аккаунта: API → JSON, без памяти, только вывод |
| `tools/account_organism_gate.py` | Исполняемая сверка live inventory ↔ index SSOT ↔ матрица ролей; без разрушительных действий |
| `tools/verify_architecture.py` | Проверка соответствия аккаунта целевой архитектуре: дубли, размеры, гигиена |
| `audit/inventory-2026-11-08.json` | Снимок-сверка аккаунта на дату мандата (42 репозиторий) |

## Запуск инструментов

```bash
export GITHUB_TOKEN="***"         # реальный токен НЕ пишется в файлы — только в переменную окружения
python3 tools/repo_inventory.py    # опись → audit/inventory-<дата>.json
python3 tools/account_organism_gate.py --inventory audit/inventory-<дата>.json --index ../index/projects.json --matrix REPOSITORY-ROLE-MATRIX-2026-12-05.md
python3 tools/verify_architecture.py audit/inventory-2026-11-08.json   # сверка с архитектурой
```

Инструменты используют только стандартную библиотеку Python 3.10+ — ноль зависимостей,
по этике аккаунта (stdlib-only, офлайн-пригодность).

## Ритуал тактов (дом-автомат)

Сверки этого штаба — такты конечного автомата. Мандат, работа, свидетельства,
пломба, уборка: **[`domovoy-ritual`](https://github.com/rtynbirf/domovoy-ritual)**
(`RITUAL-FSM.md` — устав, `house_fsm.py` — исполнение). Каждый такт заканчивается
в S0 «покой»: токены стёрты, tmp пуст, журнал append-only — принцип «UNKNOWN ≠ FALSE»
обеспечен guard-ом G4 (переход СВЕРКА→ПЛОМБА только при полных байт-фактах).

<!--ФОРЖ:ПОДВАЛ-->
---

<div align="center">
  <sub>◆ картина и штандарт — ручная ковка <a href="https://github.com/rtynbirf">КУЗНИ ПОЛИМАТ</a> · ЧЕЛОВЕК=АККАУНТ=PID1 ◆</sub>
</div>
