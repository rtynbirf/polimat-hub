#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""СВЯЗЬ-СТРАЖ — страж связи «производитель данных → приложение → опубликованный runtime».

Задача (приказ хозяина, 2026-12-09): система сама обнаруживает потерю связи
между производителем данных, приложением и опубликованным runtime — без человека
в контуре, по живому API, с честными состояниями (UNKNOWN ≠ FALSE).

Проверяемые связи (по спеке tools/chain-watch.json):
  producer_artifact  — артефакт производителя существует, свеж (ts-поле или дата
                       коммита файла), внутренние числа сходятся с живым API;
  consumer_reference — приложение реально ссылается на артефакт (не сирота);
  projection_stamp   — человеческая проекция несёт штамп того же прогона, что
                       и машинные данные (класс «карта старше паспорта»);
  runtime_deploy     — Pages-деплой (environment=github-pages, deployments API —
                       истина для build_type: workflow; /pages/builds/latest для
                       них — легаси-ложь) совпадает с HEAD ветки-источника; при
                       расхождении SHA прыгаем в контент: живые дайджесты
                       просматриваемых артефактов против репо-дайджестов;
  kind:none          — runtime-звено отсутствует по конструкции → NOT_APPLICABLE.

Состояния звена: INTACT / DEGRADED / UNKNOWN / STALE / BROKEN / NOT_APPLICABLE.
Выход: 0 — нет BROKEN/STALE; 1 — честный красный (есть разрыв). UNKNOWN не
поднимает красный сам, но печатается и пишется в state — не маскируется.

--issue (в Actions, GITHUB_TOKEN): один дедуплицированный тикет-сирена
«[СВЯЗЬ-СТРАЖ]» — открыт при разрыве, дополняется телом при повторе,
закрывается комментом «связь восстановлена» при выздоровлении.
"""
from __future__ import annotations

import argparse, hashlib, json, os, re, sys, time, urllib.parse, urllib.request
from datetime import datetime, timezone
from pathlib import Path

API = "https://api.github.com"
UA = "svyaz-strazh/1.0"

RANK = {"INTACT": 0, "NOT_APPLICABLE": 0, "DEGRADED": 1, "UNKNOWN": 2, "STALE": 3, "BROKEN": 4}
BREAKING = {"STALE", "BROKEN"}


def now() -> datetime:
    return datetime.now(timezone.utc)


def parse_ts(value: str):
    """RFC-3339 or date-only -> aware datetime (date-only = UTC midnight)."""
    if not value:
        return None
    v = value.strip().rstrip("Z").strip()
    for fmt in ("%Y-%m-%dT%H:%M:%S.%f", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%d"):
        try:
            return datetime.strptime(v[:26 if ".%f" in fmt else 19], fmt).replace(tzinfo=timezone.utc)
        except ValueError:
            continue
    return None


def base64_decode(s: str) -> bytes:
    import base64
    return base64.b64decode(s)


def iso(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


# ---------------------------------------------------------------- transport
def api_fetch(path: str, token: str | None = None):
    """GET api.github.com -> (payload dict/list, raw_text) or HTTPError marker."""
    req = urllib.request.Request(API + path, headers={
        "Accept": "application/vnd.github+json", "User-Agent": UA,
        **({"Authorization": f"token {token}"} if token else {})})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            raw = r.read()
        return json.loads(raw.decode("utf-8")), raw.decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return {"__http_error__": e.code, "__url__": path}, None
    except Exception as e:
        return {"__http_error__": 0, "__error__": str(e), "__url__": path}, None


def web_fetch(url: str):
    """Plain GET of published runtime -> bytes or None."""
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=30) as r:
            return r.read()
    except Exception:
        return None


def is_err(res) -> bool:
    return isinstance(res, dict) and "__http_error__" in res


# ---------------------------------------------------------------- links
def link_producer(cfg: dict, token: str | None) -> dict:
    repo, branch, path = cfg["repo"], cfg.get("branch", "main"), cfg["path"]
    ev = {"kind": "producer_artifact", "repo": repo, "branch": branch, "path": path}
    raw, _ = api_fetch(f"/repos/{repo}/contents/{urllib.parse.quote(path)}?ref={branch}", token)
    if is_err(raw):
        code = raw["__http_error__"]
        ev["state"] = "BROKEN" if code == 404 else "UNKNOWN"
        ev["reason"] = f"artifact fetch HTTP {code}" if code else str(raw.get("__error__"))
        return ev
    body = raw.get("content") or ""
    ev["git_blob_sha"] = raw.get("sha")
    data = None
    try:
        data = json.loads(base64_decode(body).decode("utf-8", "replace"))
    except Exception:
        data = None

    ts = None
    mode = None
    ts_field = cfg.get("ts_field")
    if data is not None and ts_field and ts_field in data:
        ts = parse_ts(str(data[ts_field]))
        mode = f"internal_field:{ts_field}"
    if ts is None:  # fallback: file last commit date
        com, _ = api_fetch(f"/repos/{repo}/commits?path={urllib.parse.quote(path)}&sha={branch}&per_page=1", token)
        if not is_err(com) and isinstance(com, list) and com:
            ts = parse_ts(com[0]["commit"]["committer"]["date"])
            mode = "file_commit_date"
    ev["ts_mode"], ev["ts"] = mode, iso(ts) if ts else None
    if ts is None:
        ev["state"], ev["reason"] = "UNKNOWN", "producer timestamp unavailable (no ts field, no commit date)"
        return ev

    age_h = (now() - ts).total_seconds() / 3600.0
    ev["age_hours"] = round(age_h, 2)
    limit = cfg.get("max_age_hours")
    if limit is not None and age_h > limit:
        ev["state"], ev["reason"] = "STALE", f"producer data is {age_h:.1f}h old (limit {limit}h)"
        return ev

    cons = cfg.get("consistency")
    if cons:
        live_res, _ = api_fetch("/users/rtynbirf", token)
        if is_err(live_res):
            ev["state"], ev["reason"] = "UNKNOWN", "live user API unavailable for consistency check"
            return ev
        live_n = live_res.get("public_repos")
        art_n = None
        if "count_regex" in cons:
            src = str(data.get(cons.get("count_field", "source"), "")) if data else ""
            m = re.search(cons["count_regex"], src)
            art_n = int(m.group(1)) if m else None
        elif data is not None:
            cur = data
            for part in cons.get("artifact_json_path", "").split("."):
                if isinstance(cur, dict) and part in cur:
                    cur = cur[part]
                else:
                    cur = None
                    break
            art_n = cur if isinstance(cur, int) else None
        ev["live_public_repos"], ev["artifact_count"] = live_n, art_n
        if art_n is None:
            ev["state"], ev["reason"] = "UNKNOWN", "artifact count field/regex not found"
            return ev
        if art_n != live_n:
            ev["state"], ev["reason"] = "BROKEN", f"count mismatch: artifact says {art_n}, live API says {live_n}"
            return ev
        ev["reason"] = f"count consistent with live API ({art_n})"
    ev["state"], ev["reason"] = "INTACT", ev.get("reason", "artifact fresh and consistent")
    return ev


def link_consumer(cfg: dict, token: str | None) -> dict:
    repo, branch = cfg["repo"], cfg.get("branch", "main")
    needle = cfg["must_contain"]
    ev = {"kind": "consumer_reference", "repo": repo, "branch": branch, "must_contain": needle, "files": []}
    hit, any_file, fetch_fail = None, False, False
    for f in cfg.get("files", []):
        res, _ = api_fetch(f"/repos/{repo}/contents/{urllib.parse.quote(f)}?ref={branch}", token)
        if is_err(res):
            if res["__http_error__"] == 404:
                ev["files"].append({"file": f, "state": "missing"})
                continue
            fetch_fail = True
            ev["files"].append({"file": f, "state": "UNKNOWN"})
            continue
        any_file = True
        text = base64_decode(res.get("content") or "").decode("utf-8", "replace")
        if needle in text:
            hit = f
            ev["files"].append({"file": f, "state": "references"})
        else:
            ev["files"].append({"file": f, "state": "no_reference"})
    if hit:
        ev["state"], ev["reason"] = "INTACT", f"'{needle}' referenced by {hit}"
    elif fetch_fail and not any_file:
        ev["state"], ev["reason"] = "UNKNOWN", "consumer files unreachable"
    elif not any_file:
        ev["state"], ev["reason"] = "BROKEN", f"consumer candidate files missing in {repo}@{branch}"
    else:
        ev["state"], ev["reason"] = "BROKEN", (
            f"orphan producer: no file among {cfg.get('files')} references '{needle}' — "
            "производитель пишет данные, приложение их не читает")
    return ev


def link_projection(cfg: dict, producer_ts, token: str | None) -> dict:
    repo, branch, path = cfg["repo"], cfg.get("branch", "main"), cfg["path"]
    ev = {"kind": "projection_stamp", "repo": repo, "branch": branch, "path": path}
    res, _ = api_fetch(f"/repos/{repo}/contents/{urllib.parse.quote(path)}?ref={branch}", token)
    if is_err(res):
        code = res["__http_error__"]
        ev["state"] = "BROKEN" if code == 404 else "UNKNOWN"
        ev["reason"] = f"projection fetch HTTP {code}" if code else str(res.get("__error__"))
        return ev
    text = base64_decode(res.get("content") or "").decode("utf-8", "replace")
    m = re.search(cfg["stamp_regex"], text)
    if not m:
        ev["state"], ev["reason"] = "UNKNOWN", "no generation stamp found in projection"
        return ev
    stamp = parse_ts(m.group(1))
    ev["stamp"] = iso(stamp) if stamp else m.group(1)
    if stamp is None or producer_ts is None:
        ev["state"], ev["reason"] = "UNKNOWN", "stamp or producer ts unparseable"
        return ev
    delta_h = (producer_ts - stamp).total_seconds() / 3600.0
    ev["delta_hours"] = round(delta_h, 2)
    if abs(delta_h) < 26:  # same generation run (nightly cadence tolerance)
        ev["state"], ev["reason"] = "INTACT", "projection stamp matches producer run"
    else:
        ev["state"], ev["reason"] = "STALE", (
            f"projection stamp {ev['stamp']} is behind producer run {iso(producer_ts)} by {delta_h:.1f}h")
    return ev


def _repo_blob_digest(repo: str, path: str, ref: str, token: str | None):
    res, _ = api_fetch(f"/repos/{repo}/contents/{urllib.parse.quote(path)}?ref={ref}", token)
    if is_err(res):
        return None
    return hashlib.sha256(base64_decode(res.get("content") or b"")).hexdigest()


def link_runtime(cfg: dict, token: str | None) -> dict:
    repo, branch = cfg["repo"], cfg.get("branch", "main")
    env = cfg.get("environment", "github-pages")
    ev = {"kind": "runtime_deploy", "repo": repo, "branch": branch, "environment": env}
    deps, _ = api_fetch(f"/repos/{repo}/deployments?environment={env}&per_page=5", token)
    if is_err(deps):
        ev["state"], ev["reason"] = "UNKNOWN", f"deployments API HTTP {deps['__http_error__']}"
        return ev
    if not isinstance(deps, list) or not deps:
        ev["state"], ev["reason"] = "BROKEN", "no github-pages deployment exists — runtime never published"
        return ev
    dep = sorted(deps, key=lambda d: d.get("created_at") or "")[-1]
    ev["deployed_sha"], ev["deployed_at"] = dep["sha"], dep.get("created_at")
    sts, _ = api_fetch(f"/repos/{repo}/deployments/{dep['id']}/statuses?per_page=1", token)
    if not is_err(sts) and isinstance(sts, list) and sts:
        ev["deploy_status"] = sts[0].get("state")
    if ev.get("deploy_status") not in (None, "success"):
        ev["state"], ev["reason"] = "BROKEN", f"latest deployment status = {ev['deploy_status']}"
        return ev
    head, _ = api_fetch(f"/repos/{repo}/commits/{branch}", token)
    if is_err(head):
        ev["state"], ev["reason"] = "UNKNOWN", f"branch HEAD fetch HTTP {head['__http_error__']}"
        return ev
    head_sha = head["sha"]
    ev["head_sha"] = head_sha
    if dep["sha"] == head_sha and ev.get("deploy_status") == "success":
        ev["state"], ev["reason"] = "INTACT", "deployed commit == source branch HEAD, deploy success"
        return ev
    # SHA differs -> probe served content (SHA alone lies for dm-only ticks)
    mismatch, probes = [], []
    for p in cfg.get("probes", []):
        live = web_fetch(p["url"])
        if live is None:
            probes.append({"path": p["path"], "state": "UNREACHABLE"})
            mismatch.append(p["path"])
            continue
        live_d = hashlib.sha256(live).hexdigest()
        repo_d = _repo_blob_digest(repo, p["path"], head_sha, token)
        ok = repo_d is not None and live_d == repo_d
        probes.append({"path": p["path"], "live_sha256": live_d[:16], "repo_sha256": (repo_d or "")[:16], "state": "MATCH" if ok else "MISMATCH"})
        if not ok:
            mismatch.append(p["path"])
    ev["probes"] = probes
    if mismatch:
        ev["state"], ev["reason"] = "BROKEN", f"published runtime diverges from HEAD content: {', '.join(mismatch)}"
        return ev
    cmp_res, _ = api_fetch(f"/repos/{repo}/compare/{dep['sha']}...{head_sha}", token)
    behind = cmp_res.get("ahead_by") if not is_err(cmp_res) else None
    ev["head_ahead_by"] = behind
    ev["state"], ev["reason"] = "DEGRADED", (
        f"deployed SHA {dep['sha'][:10]} behind HEAD {head_sha[:10]} (by {behind} commits), "
        "but served content matches HEAD — deploy lag on non-served/low-value commits")
    return ev


# ---------------------------------------------------------------- engine
def worst(states):
    return max(states, key=lambda s: RANK.get(s, 4)) if states else "UNKNOWN"


def run_chain(chain: dict, token: str | None) -> dict:
    out = {"id": chain["id"], "title": chain.get("title", chain["id"]), "links": []}
    prod_ev = None
    producer_ts = None
    p = chain.get("producer")
    if p:
        prod_ev = link_producer(p, token)
        out["links"].append(prod_ev)
        producer_ts = parse_ts(prod_ev.get("ts") or "")
    for a in chain.get("app", []):
        kind = a.get("kind", "consumer_reference")
        if kind == "projection_stamp":
            out["links"].append(link_projection(a, producer_ts, token))
        else:
            out["links"].append(link_consumer(a, token))
    rt = chain.get("runtime")
    if rt is None or rt.get("kind") == "none":
        out["links"].append({"kind": "runtime_deploy", "state": "NOT_APPLICABLE",
                             "reason": "no published runtime for this chain (by construction)"})
    elif rt.get("kind") == "deploy":
        out["links"].append(link_runtime(rt, token))
    out["verdict"] = worst([l["state"] for l in out["links"]])
    return out


def build_state(spec: dict, token: str | None) -> dict:
    chains = [run_chain(c, token) for c in spec.get("chains", [])]
    overall = worst([c["verdict"] for c in chains])
    head_res, _ = api_fetch("/repos/rtynbirf/polimat-hub/commits/main", token)
    return {
        "schema_version": "1.0",
        "guard": "СВЯЗЬ-СТРАЖ",
        "generated_at": iso(now()),
        "watch_repo": "rtynbirf/polimat-hub",
        "watch_head": head_res.get("sha") if not is_err(head_res) else None,
        "chain_ok": overall not in BREAKING,
        "overall": overall,
        "chains": chains,
    }


# ---------------------------------------------------------------- issue sirena
def issue_call(method: str, path: str, token: str, payload: dict | None = None):
    req = urllib.request.Request(
        API + path, method=method,
        data=json.dumps(payload).encode() if payload is not None else None,
        headers={"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json",
                 "Content-Type": "application/json", "User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        try:
            return json.loads(e.read().decode())
        except Exception:
            return {"__http_error__": e.code}


def sirena(state: dict, token: str, repo: str) -> dict:
    """One deduped alarm issue: open on breakage, append history on change,
    stay silent when the broken-set is unchanged (no notification spam),
    close with a recovery comment when the chains heal."""
    broken = [c for c in state["chains"] if c["verdict"] in BREAKING]
    search = issue_call("GET", f"/repos/{repo}/issues?state=open&per_page=50", token)
    mine = [i for i in (search if isinstance(search, list) else [])
            if i.get("title", "").startswith("[СВЯЗЬ-СТРАЖ]")]
    states_line = ", ".join(f"{c['id']}={c['verdict']}" for c in state["chains"])
    sep = "\n---\n**Журнал прогонов**\n"
    if broken:
        lines = [f"- `{c['id']}` → **{c['verdict']}** — " + "; ".join(
            l.get("reason", "") for l in c["links"] if l["state"] == c["verdict"]) for c in broken]
        top = (f"Страж связи обнаружил потерю связи в цепочках дома (прогон {state['generated_at']}, "
               f"watch HEAD {state.get('watch_head')}):\n\n" + "\n".join(lines))
        if mine:
            body = mine[0].get("body") or ""
            hist = body.split(sep, 1)[1] if sep in body else ""
            last = [x for x in hist.splitlines() if x.strip().startswith("- ")]
            if last and last[-1].strip().endswith(states_line):
                return {"action": "unchanged", "issue": mine[0]["number"]}
            new_body = top + sep + (hist.rstrip() + "\n" if hist.strip() else "")
            new_body += "- " + state["generated_at"] + ": " + states_line
            n = issue_call("PATCH", f"/repos/{repo}/issues/{mine[0]['number']}", token,
                           {"body": new_body, "state": "open"})
            return {"action": "updated", "issue": n.get("number")}
        n = issue_call("POST", f"/repos/{repo}/issues", token,
                       {"title": f"[СВЯЗЬ-СТРАЖ] потеря связи: {', '.join(c['id'] for c in broken)}",
                        "body": top + sep + "- " + state["generated_at"] + ": " + states_line,
                        "labels": ["chain-watch", "guard"]})
        return {"action": "opened", "issue": n.get("number")}
    if mine:
        issue_call("POST", f"/repos/{repo}/issues/{mine[0]['number']}/comments", token,
                   {"body": f"Связь восстановлена (прогон {state['generated_at']}): все цепи "
                            f"{', '.join(c['verdict'] for c in state['chains'])}."})
        n = issue_call("PATCH", f"/repos/{repo}/issues/{mine[0]['number']}", token, {"state": "closed"})
        return {"action": "closed", "issue": n.get("number")}
    return {"action": "none"}


# ---------------------------------------------------------------- report
def render_md(state: dict) -> str:
    icon = {"INTACT": "OK", "DEGRADED": "ЖЁЛТ", "UNKNOWN": "?", "STALE": "ПРОТУХЛО",
            "BROKEN": "РАЗРЫВ", "NOT_APPLICABLE": "—"}
    L = [f"# СВЯЗЬ-СТРАЖ · состояние цепей {state['generated_at']}", "",
         f"Вердикт: **{state['overall']}** · chain_ok = **{state['chain_ok']}** · watch HEAD `{state.get('watch_head')}`", ""]
    for c in state["chains"]:
        L.append(f"## {c['id']} — {c['verdict']}")
        L.append(f"_{c['title']}_")
        L.append("| звено | состояние | факты |")
        L.append("|---|---|---|")
        for l in c["links"]:
            facts = []
            for k in ("repo", "branch", "path", "ts", "age_hours", "live_public_repos", "artifact_count",
                      "deployed_sha", "head_sha", "deploy_status", "head_ahead_by", "stamp", "delta_hours", "must_contain"):
                if l.get(k) is not None:
                    facts.append(f"{k}={l[k]}")
            for pr in l.get("probes", []) or []:
                facts.append(f"probe {pr['path']}: {pr['state']}")
            reason = (l.get("reason") or "").replace("|", "/")
            L.append(f"| {l.get('kind')} ({icon.get(l['state'], l['state'])}) | **{l['state']}** | {reason}"
                     + (" · " + " · ".join(facts) if facts else "") + " |")
        L.append("")
    return "\n".join(L) + "\n"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--spec", default="tools/chain-watch.json")
    ap.add_argument("--out", default=None, help="write machine state JSON here")
    ap.add_argument("--md", default=None, help="write human MD report here")
    ap.add_argument("--issue", action="store_true", help="file/update/close deduped alarm issue (needs GITHUB_TOKEN)")
    ap.add_argument("--print", action="store_true")
    a = ap.parse_args(argv)
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or None
    spec = json.loads(Path(a.spec).read_text(encoding="utf-8"))
    state = build_state(spec, token)
    if a.issue and token and os.environ.get("GITHUB_REPOSITORY"):
        state["sirena"] = sirena(state, token, os.environ["GITHUB_REPOSITORY"])
    # state/md are written AFTER the sirena so the file records its result too
    if a.out:
        p = Path(a.out); p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if a.md:
        p = Path(a.md); p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(render_md(state), encoding="utf-8")
    if a.print:
        print(json.dumps(state, ensure_ascii=False, indent=2)[:4000])
    worst_chain = state["overall"]
    broken = [c["id"] for c in state["chains"] if c["verdict"] in BREAKING]
    print(f"[СВЯЗЬ-СТРАЖ] overall={worst_chain} chain_ok={state['chain_ok']} broken={broken or 'none'}")
    return 1 if broken else 0


if __name__ == "__main__":
    raise SystemExit(main())
