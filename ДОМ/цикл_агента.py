#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ДОМ/цикл_агента.py · v1 — алгоритм сессии агента как исполняемый автомат.

Закон дома №23: каждая работа — конечный автомат
  ВЗЯЛ → СДЕЛАЛ → УБРАЛ → ДОМ_ЧИСТ (или честный ПЕРЕДАЛ).
Этот скрипт — не текст О правилах, а исполнитель правил:

  ОБХОД    состояние дома ВЫЧИСЛЯЕТСЯ из фактов (гейты, очередь, артефакты,
           возраст ПУЛЬСа, синхронизация с origin), не декларируется;
  ОЧЕРЕДЬ  ДОМ/очередь.jsonl — append-only события; статус задачи = статус
           её последнего события; поле «виновный» запрещено (бесвинно, SRE);
  СДЕЛАЛ   машиноисполнимые шаги: copy_artifacts, api_comment, open_pr,
           pulse_refresh, verify_only; неизвестный шаг или недоступный
           источник = честный ПЕРЕДАЛ LLM-смене, а не выдуманный успех;
  УБРАЛ    свидетельство в ДОМ/журнал_цикла.jsonl — append-only хэш-цепь
           (правка/стирание рвёт цепь = санкция), затем тик-коммит и пуш
           текущей ветки (ретрай после pull --rebase);
  ДОМ_ЧИСТ ставится только по факту шага.

Расписание: .github/workflows/dom-agent-cycle.yml (3 такта/сутки) и локальная
смена дома. Токен только из env (GH_TOKEN/GITHUB_TOKEN). НЕ СЕКРЕТ: скрипт
токен не хранит и не печатает. Python 3.9+, stdlib only.

Режимы:
  --прогон      полный цикл (гейты → очередь → сделать → убрать → тик)
  --обход       только вычислить состояние дома (JSON) и выйти
  --selftest    вектора автомата (offline)
  --максимум N  сколько открытых задач брать за такт (по умолчанию 3)
  --без-пуша    полный цикл без тик-коммита (драй)
"""
import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ДОМ = ROOT / "ДОМ"
ОЧЕРЕДЬ_ПУТЬ = ДОМ / "очередь.jsonl"
ЖУРНАЛ_ПУТЬ = ДОМ / "журнал_цикла.jsonl"
REPO = "rtynbirf/polimat-hub"
WF_NAME = "dom-agent-cycle.yml"
ЗАПРЕЩЁННЫЕ_ПОЛЯ = ("виновный", "вина_на", "виновник", "blame", "culprit", "имя_потерпевшего")
СТАТУСЫ = ("ОТКРЫТА", "ВЗЯТ", "ДОМ_ЧИСТ", "ПЕРЕДАЛ")
ИСПОЛНИТЕЛЬ = os.environ.get("ДОМ_ИСПОЛНИТЕЛЬ", "дом-цикл")


def _sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def token():
    """Токен только из env. Не печатается, не хранится."""
    return os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN") or ""


def run(cmd, cwd=None, env=None, timeout=120):
    try:
        p = subprocess.run(cmd, cwd=str(cwd or ROOT), env=env,
                           capture_output=True, text=True, timeout=timeout)
        return p.returncode, (p.stdout or "") + (p.stderr or "")
    except Exception as e:  # noqa: BLE001 — честный счётчик провалов
        return 1, f"исключение: {e}"


def blameless_scan(obj, where, reasons):
    """Бесвинно: поля о виновности запрещены схемой дома."""
    if isinstance(obj, dict):
        for k, v in obj.items():
            if str(k).lower() in ЗАПРЕЩЁННЫЕ_ПОЛЯ:
                reasons.append(f"БЕСВИННО НАРУШЕНО: поле {k!r} в {where} запрещено схемой")
            blameless_scan(v, where, reasons)
    elif isinstance(obj, list):
        for item in obj:
            blameless_scan(item, where, reasons)


def api(url, tok, method="GET", payload=None):
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(url, data=data, method=method, headers={
        "Authorization": f"Bearer {tok}", "Accept": "application/vnd.github+json",
        "User-Agent": "dom-agent-cycle"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            body = r.read().decode()
            return r.status, (json.loads(body) if body else {})
    except Exception as e:  # noqa: BLE001
        return None, {"__error__": str(e)}


# ------------------------------------------------------------ журнал (цепь)
def journal_append(path, record):
    """Дописывание с хэш-цепью: строка i несёт prev=sha256(строки i-1)."""
    path = Path(path)
    prev = ""
    if path.exists():
        lines = [l for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]
        if lines:
            prev = _sha(lines[-1])
    rec = dict(record)
    rec["prev"] = prev
    line = json.dumps(rec, ensure_ascii=False, sort_keys=True)
    with path.open("a", encoding="utf-8") as fh:
        fh.write(line + "\n")


def journal_verify(path):
    """Цепь цела? Возвращает (ок, сообщения)."""
    path = Path(path)
    reasons, msgs = [], []
    if not path.exists():
        return True, ["ЖУРНАЛ: пуст (тактов не было)"]
    prev, n = "", 0
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        try:
            rec = json.loads(line)
        except Exception:
            return False, [f"ЖУРНАЛ ПОРВАН: строка {n+1} не JSON"]
        blameless_scan(rec, f"журнал строка {n+1}", reasons)
        if rec.get("prev") != prev:
            return False, [f"ЖУРНАЛ ПОРВАН: строка {n+1} несёт чужой prev"]
        prev = _sha(line)
        n += 1
    return True, [f"ЖУРНАЛ ЦЕЛ: цепь {n} звеньев"]


# ------------------------------------------------------------ очередь
def queue_read(path=None):
    """События очереди: append-only; статус задачи = её последнее событие.
    Путь резолвится В МОМЕНТ ВЫЗОВА (не дефолт-аргументом — иначе selftest
    писал бы тестовые события в настоящую очередь дома)."""
    p = Path(path) if path else Path(ОЧЕРЕДЬ_ПУТЬ)
    events = []
    if p.exists():
        for line in p.read_text(encoding="utf-8").splitlines():
            if line.strip():
                try:
                    events.append(json.loads(line))
                except Exception:
                    pass
    latest = {}
    order = []
    spec = {}
    for ev in events:
        i = ev.get("id")
        if i not in latest:
            order.append(i)
        latest[i] = ev
        if ev.get("тип") == "задача":
            spec[i] = ev
    # Семантика такта 2026-12-15T22:22Z: переход (ВЗЯТ/ПЕРЕДАЛ/...) не несёт
    # спецификацию — она живёт в событии-задаче. Итоговая карточка: поля
    # спецификации из последнего события-задачи, статус — из последнего события.
    tasks = []
    for i in order:
        base = dict(spec.get(i) or {})
        base.update(latest[i])
        base["статус"] = latest[i].get("статус")
        tasks.append(base)
    return events, tasks


def queue_append(task_id, status, details=None):
    """Переход задачи мимо таблицы запрещён: ВЗЯТ только из ОТКРЫТА и т.д."""
    allowed = {("ОТКРЫТА", "ВЗЯТ"), ("ВЗЯТ", "ДОМ_ЧИСТ"), ("ВЗЯТ", "ПЕРЕДАЛ"),
               ("ПЕРЕДАЛ", "ОТКРЫТА"), ("ДОМ_ЧИСТ", "ОТКРЫТА")}
    _, tasks = queue_read()
    cur = next((t for t in tasks if t.get("id") == task_id), None)
    cur_status = (cur or {}).get("статус", "ОТКРЫТА")
    if (cur_status, status) not in allowed:
        return False, f"ПЕРЕХОД ЗАПРЕЩЁН: {cur_status} → {status}"
    rec = {"тип": "переход", "id": task_id, "дата": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
           "исполнитель": ИСПОЛНИТЕЛЬ, "статус": status}
    if details:
        rec["детали"] = details
    reasons = []
    blameless_scan(rec, f"очередь {task_id}", reasons)
    if reasons:
        return False, "; ".join(reasons)
    with Path(ОЧЕРЕДЬ_ПУТЬ).open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(rec, ensure_ascii=False, sort_keys=True) + "\n")
    return True, f"{task_id}: {cur_status} → {status}"


# ------------------------------------------------------------ гейты
def gates():
    res = {}
    rc, _ = run([sys.executable, str(ДОМ / "avtomat.py"), "--selftest"])
    res["автомат_selftest"] = rc == 0
    rc2, _ = run([sys.executable, str(ROOT / "tests" / "test_smoke.py")])
    res["смоук_тела"] = rc2 == 0
    return res


# ------------------------------------------------------------ шаги
def step_copy_artifacts(args):
    src = Path(args.get("источник", ""))
    dest = ROOT / args.get("каталог", "")
    files = args.get("файлы", [])
    if not src.is_dir():
        return False, f"источник недоступен: {src}"
    dest.mkdir(parents=True, exist_ok=True)
    copied, sums = [], []
    for name in files:
        p = src / name
        if not p.is_file() or p.stat().st_size == 0:
            return False, f"файл отсутствует или пуст: {p}"
        shutil.copy2(p, dest / name)
        copied.append(name)
        sums.append(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {name}")
    (dest / "SHA256SUMS.txt").write_text("\n".join(sums) + "\n", encoding="utf-8")
    return True, {"скопировано": copied, "каталог": str(dest.relative_to(ROOT))}


def step_api_comment(args):
    tok = token()
    if not tok:
        return False, "нет токена в env (GH_TOKEN/GITHUB_TOKEN) — честный ПЕРЕДАЛ"
    issue = args.get("issue")
    marker = args.get("маркер", "дом-цикл")
    body_path = Path(args["файл"])
    body = body_path.read_text(encoding="utf-8") if body_path.is_absolute() else (ROOT / args["файл"]).read_text(encoding="utf-8")
    st, comments = api(f"https://api.github.com/repos/{REPO}/issues/{issue}/comments?per_page=100", tok)
    if isinstance(comments, list) and any(marker in (c.get("body") or "") for c in comments):
        return True, f"комментарий с маркером {marker!r} уже есть — дедупликация, шаг не повторяется"
    st2, resp = api(f"https://api.github.com/repos/{REPO}/issues/{issue}/comments", tok,
                    method="POST", payload={"body": body})
    if st2 in (200, 201):
        return True, {"комментарий": resp.get("html_url"), "issue": issue}
    return False, f"API {st2}: {resp.get('__error__', resp.get('message', 'неизвестно'))}"


def step_open_pr(args):
    tok = token()
    if not tok:
        return False, "нет токена в env (GH_TOKEN/GITHUB_TOKEN) — честный ПЕРЕДАЛ"
    head, base = args.get("голова"), args.get("база", "main")
    # находка такта 2026-12-15: ветка LAW-03 была на origin и удалена БЕЗ merge.
    # Дверь дома восстанавливается самим циклом: если головы нет на origin,
    # а локальная ветка есть — цикл сам возвращает её в мир, потом открывает PR.
    rc, out = run(["git", "ls-remote", "origin", f"refs/heads/{head}"])
    if not out.strip():
        rc2, _ = run(["git", "rev-parse", "--verify", f"refs/heads/{head}"])
        if rc2 != 0:
            return False, f"ветка {head} не найдена ни на origin, ни локально — честный ПЕРЕДАЛ"
        url = f"https://x-access-token:{tok}@github.com/{REPO}.git"
        rc3, out3 = run(["git", "push", url, f"refs/heads/{head}:refs/heads/{head}"], timeout=180)
        if rc3 != 0:
            return False, f"ветка {head} отсутствует на origin, пуш не прошёл: {out3.strip()[-200:]}"
    st, pulls = api(f"https://api.github.com/repos/{REPO}/pulls?state=open&per_page=100", tok)
    if isinstance(pulls, list):
        for p in pulls:
            if p.get("head", {}).get("ref") == head:
                return True, f"PR уже открыт: #{p['number']} {p['html_url']}"
    st2, resp = api(f"https://api.github.com/repos/{REPO}/pulls", tok, method="POST", payload={
        "title": args.get("заголовок", head), "head": head, "base": base,
        "body": args.get("тело", "")})
    if st2 in (200, 201):
        return True, {"pr": f"#{resp['number']}", "url": resp["html_url"]}
    return False, f"API {st2}: {resp.get('__error__', resp.get('message', 'неизвестно'))}"


def step_pulse_refresh(args):
    tok = token()
    if not tok:
        return False, "нет токена в env — Единое Сердце не бьёт вслепую (UNKNOWN ≠ FALSE)"
    env = dict(os.environ, GITHUB_TOKEN=tok)
    rc, out = run([sys.executable, str(ROOT / "tools" / "pulse_heart.py")], env=env, timeout=560)
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    pulse = ROOT / "PULSE.md"
    ok = rc == 0 and pulse.exists() and today in pulse.read_text(encoding="utf-8")
    tail = out.strip().splitlines()[-1] if out.strip() else ""
    return ok, ({"результат": tail} if ok else f"пульс не пробился: rc={rc}; {tail}")


def step_verify_only(args):
    g = gates()
    return all(g.values()), g


ШАГИ = {"copy_artifacts": step_copy_artifacts, "api_comment": step_api_comment,
        "open_pr": step_open_pr, "pulse_refresh": step_pulse_refresh,
        "verify_only": step_verify_only}


def выполнить_задачу(task):
    tid = task.get("id", "?")
    ok, msg = queue_append(tid, "ВЗЯТ")
    if not ok:
        return False, msg
    step = task.get("шаг")
    fn = ШАГИ.get(step)
    if fn is None:
        ok2, msg2 = queue_append(tid, "ПЕРЕДАЛ", {"причина": f"неизвестный шаг {step!r}"})
        return ok2, f"{tid}: неизвестный шаг {step!r} — честный ПЕРЕДАЛ"
    try:
        done, details = fn(task.get("аргументы") or {})
    except Exception as e:  # noqa: BLE001 — шаг не может врать об успехе
        done, details = False, f"исключение шага: {e}"
    status = "ДОМ_ЧИСТ" if done else "ПЕРЕДАЛ"
    ok3, msg3 = queue_append(tid, status, {"результат": details})
    return ok3 and done, f"{tid} [{step}]: {status} · {details}"


# ------------------------------------------------------------ обход
def обход():
    st = {"дата": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
          "исполнитель": ИСПОЛНИТЕЛЬ}
    rc, out = run(["git", "rev-parse", "HEAD"])
    st["HEAD"] = out.strip()[:12]
    rc, out = run(["git", "branch", "--show-current"])
    st["ветка"] = out.strip() or "(detached)"
    rc, out = run(["git", "status", "--porcelain"])
    st["грязных_путей"] = len([l for l in out.splitlines() if l.strip()])
    st["гейты"] = gates()
    events, tasks = queue_read()
    cur = {}
    for t in tasks:
        cur.setdefault(t.get("статус", "?"), []).append(t.get("id"))
    st["очередь"] = {k: v for k, v in cur.items()}
    st["журнал"] = journal_verify(ЖУРНАЛ_ПУТЬ)[1]
    art = ДОМ / "артефакты" / "SUCP-0.2" / "SUCP-0.2-architecture-decision.pdf"
    st["артефакты_SUCP_0_2"] = f"есть ({art.stat().st_size} Б)" if art.is_file() else "нет"
    pulse = ROOT / "PULSE.md"
    if pulse.exists():
        try:
            head = pulse.read_text(encoding="utf-8")[:40]
            year = head.split("·")[-1].strip()[:10]
            d0 = datetime.strptime(year, "%Y-%m-%d")
            st["ПУЛЬС_возраст_дней"] = (datetime.now(timezone.utc).replace(tzinfo=None) - d0).days
        except Exception:
            st["ПУЛЬС_возраст_дней"] = None
    else:
        st["ПУЛЬС_возраст_дней"] = None
    tok = token()
    if tok:
        st2, issue = api(f"https://api.github.com/repos/{REPO}/issues/118", tok)
        if isinstance(issue, dict) and issue.get("state"):
            st["issue_118"] = {"состояние": issue["state"], "комментариев": issue.get("comments")}
        st3, runs = api(f"https://api.github.com/repos/{REPO}/actions/runs?branch=main&per_page=5", tok)
        if isinstance(runs, dict):
            fresh = [r for r in runs.get("workflow_runs", []) if r.get("conclusion") == "failure"]
            st["красные_прогоны_на_main_из_5"] = len(fresh)
    hard = [k for k, v in st["гейты"].items() if not v]
    st["вердикт"] = "КРАСНЫЙ" if hard else (
        "ЖЁЛТЫЙ" if cur.get("ОТКРЫТА") or st.get("ПУЛЬС_возраст_дней") not in (None, 0, 1) else "ЗЕЛЁНЫЙ")
    return st


# ------------------------------------------------------------ прогон
def прогон(максимум=3, без_пуша=False):
    summary = {"такт": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "исполнитель": ИСПОЛНИТЕЛЬ}
    g = gates()
    summary["гейты"] = g
    events, tasks = queue_read()
    open_ids = [t["id"] for t in tasks if t.get("статус") == "ОТКРЫТА"][:максимум]
    closed = []
    for tid in open_ids:
        task = next(t for t in tasks if t["id"] == tid)
        ok, msg = выполнить_задачу(task)
        closed.append({"id": tid, "итог": msg})
    summary["задачи"] = closed
    summary["журнал"] = journal_verify(ЖУРНАЛ_ПУТЬ)[1]
    # УБРАЛ: свидетельство такта в хэш-цепь
    n_ok = len([c for c in closed if "ДОМ_ЧИСТ" in c["итог"]])
    n_transfer = len([c for c in closed if "ПЕРЕДАЛ" in c["итог"]])
    verdict = обход()["вердикт"]
    journal_append(ЖУРНАЛ_ПУТЬ, {"дата": summary["такт"], "тип": "такт",
                                 "исполнитель": ИСПОЛНИТЕЛЬ, "гейты": g,
                                 "взято": len(open_ids), "закрыто": n_ok,
                                 "передано": n_transfer, "вердикт": verdict})
    summary["свидетельство"] = "ДОМ/журнал_цикла.jsonl (append-only, хэш-цепь)"
    # УБРАЛ: тик-коммит и пуш
    if без_пуша:
        summary["тик"] = "драй: без коммита"
        return summary, 0 if not [k for k, v in g.items() if not v] else 2
    paths = [p for p in ["ДОМ", ".github/workflows", "PULSE.md", "audit"] if (ROOT / p).exists()]
    rc1, _ = run(["git", "add", "--"] + paths)
    rc2, out = run(["git", "diff", "--cached", "--quiet"])
    if rc2 == 0:
        summary["тик"] = "изменений нет — тик не нужен"
        return summary, 0 if not [k for k, v in g.items() if not v] else 2
    msg = (f"[дом-цикл] тик: закрыто {n_ok} · передано {n_transfer} · "
           f"гейты {'зелёные' if all(g.values()) else 'КРАСНЫЕ'} · {summary['такт'][:10]} [skip ci]")
    rc3, out = run(["git", "commit", "-m", msg])
    branch = run(["git", "branch", "--show-current"])[1].strip()
    pushed = push_ветку(branch, token())
    summary["тик"] = {"коммит": msg, "ветка": branch, "пуш": pushed}
    return summary, 0 if (all(g.values()) and pushed) else 2


def push_ветку(branch, tok):
    url = f"https://x-access-token:{tok}@github.com/{REPO}.git" if tok else "origin"
    rc, out = run(["git", "push", url, branch], timeout=180)
    if rc == 0:
        return "ок"
    run(["git", "fetch", url, branch], timeout=180)
    rc, _ = run(["git", "rebase", "FETCH_HEAD"])
    if rc == 0:
        rc2, out = run(["git", "push", url, branch], timeout=180)
        if rc2 == 0:
            return "ок (после rebase)"
    return f"НЕ ПРОПУСТИЛОСЬ: {out.strip()[-300:]}"


# ------------------------------------------------------------ selftest
def selftest():
    import tempfile
    global ОЧЕРЕДЬ_ПУТЬ
    ok = fail = 0

    def vector(name, cond):
        nonlocal ok, fail
        ok += 1 if cond else 0
        fail += 0 if cond else 1
        print(f"  вектор {ok + fail}: {name} [{'OK' if cond else 'ПРОВАЛ'}]")

    with tempfile.TemporaryDirectory() as td:
        jp = Path(td) / "журнал_цикла.jsonl"
        journal_append(jp, {"дата": "2026-12-16", "тип": "такт", "вердикт": "ЗЕЛЁНЫЙ"})
        journal_append(jp, {"дата": "2026-12-16", "тип": "такт", "вердикт": "ЖЁЛТЫЙ"})
        v1, msgs = journal_verify(jp)
        vector("хэш-цепь журнала цела после 2 дозаписей", v1)
        lines = jp.read_text(encoding="utf-8").splitlines()
        rec = json.loads(lines[0])
        rec["вердикт"] = "переписанное свидетельство"
        lines[0] = json.dumps(rec, ensure_ascii=False, sort_keys=True)
        jp.write_text("\n".join(lines) + "\n", encoding="utf-8")
        v2, _ = journal_verify(jp)
        vector("переписанная строка рвёт цепь = санкция", not v2)
        blame = {"тип": "такт", "виновный": "кто-то"}
        reasons = []
        blameless_scan(blame, "test", reasons)
        vector("поле «виновный» ловится схемой (бесвинно)", any("БЕСВИННО" in x for x in reasons))
    # очередь: последний статус побеждает, запрещённые переходы отсекаются
    with tempfile.TemporaryDirectory() as td:
        saved = ОЧЕРЕДЬ_ПУТЬ
        ОЧЕРЕДЬ_ПУТЬ = Path(td) / "очередь.jsonl"
        with ОЧЕРЕДЬ_ПУТЬ.open("w", encoding="utf-8") as fh:
            fh.write(json.dumps({"тип": "задача", "id": "Т", "статус": "ОТКРЫТА", "шаг": "неттакого"}, ensure_ascii=False) + "\n")
            fh.write(json.dumps({"тип": "переход", "id": "Т", "статус": "ВЗЯТ"}, ensure_ascii=False) + "\n")
        _, tasks = queue_read()
        vector("статус задачи = её последнее событие (ВЗЯТ)", tasks[0]["статус"] == "ВЗЯТ")
        ok1, _ = queue_append("Т", "СНЕСЕНА")
        vector("переход мимо таблицы запрещён (ВЗЯТ→СНЕСЕНА)", not ok1)
        with ОЧЕРЕДЬ_ПУТЬ.open("w", encoding="utf-8") as fh:
            fh.write(json.dumps({"тип": "задача", "id": "Т", "статус": "ОТКРЫТА", "шаг": "неттакого"}, ensure_ascii=False) + "\n")
        res = выполнить_задачу({"id": "Т", "шаг": "неттакого"})
        _, tasks = queue_read()
        vector("неизвестный шаг = честный ПЕРЕДАЛ, не краш", tasks[0]["статус"] == "ПЕРЕДАЛ")
        ОЧЕРЕДЬ_ПУТЬ = saved
    res = step_copy_artifacts({"источник": "/nonexistent-нет-такого", "каталог": "временный", "файлы": []})
    vector("недоступный источник = честный отказ, не выдумка", res[0] is False)
    g = gates()
    vector("гейты дома зелёные (автомат + смоук)", all(g.values()))
    print(f"ДОМ-ЦИКЛ: векторы {ok}/{ok + fail}; статус вычисляется, честный ПЕРЕДАЛ работает")
    return fail == 0


# ------------------------------------------------------------ main
def main():
    ap = argparse.ArgumentParser(description="цикл агента дома (закон №23)")
    ap.add_argument("--прогон", action="store_true")
    ap.add_argument("--обход", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--максимум", type=int, default=3)
    ap.add_argument("--без-пуша", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        sys.exit(0 if selftest() else 1)
    if a.обход:
        print(json.dumps(обход(), ensure_ascii=False, indent=1))
        sys.exit(0)
    if a.прогон:
        summary, rc = прогон(максимум=a.максимум, без_пуша=a.без_пуша)
        print(json.dumps(summary, ensure_ascii=False, indent=1))
        sys.exit(rc)
    ap.print_help()
    sys.exit(1)


if __name__ == "__main__":
    main()
