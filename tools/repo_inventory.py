#!/usr/bin/env python3
"""repo_inventory.py — полная опись аккаунта GitHub: API → JSON.

Только stdlib. Токен берётся из GITHUB_TOKEN, в файлы не пишется.
Вывод: audit/inventory-YYYY-MM-DD.json
"""
import json
import os
import sys
import urllib.request
from urllib.parse import quote
from datetime import date

sys.path.insert(0, os.path.dirname(__file__))
from gh_list import get_repos

API = "https://api.github.com"


def api(url: str):
    token = os.environ["GITHUB_TOKEN"]
    req = urllib.request.Request(
        url,
        headers={
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json",
            "User-Agent": "polimat-hub",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode("utf-8", "replace"))


def main() -> int:
    try:
        me = api(f"{API}/user")          # пользовательский PAT
    except Exception:
        me = {}                          # installation-токен: /user недоступен — не врём, просто пусто
    repos, source = get_repos()
    # Resolve each default-branch HEAD independently. Failures remain UNKNOWN,
    # never silently copied from the index or inferred from a stale snapshot.
    enriched = []
    for r in repos:
        row = dict(r)
        branch = r.get("default_branch") or ""
        row["head_sha"] = None
        if branch:
            try:
                owner = r.get("owner", {}).get("login") or "rtynbirf"
                commit = api(f"{API}/repos/{owner}/{r['name']}/commits/{quote(branch, safe='')}")
                row["head_sha"] = commit.get("sha")
            except Exception:
                pass
        enriched.append(row)
    repos = enriched
    inventory = {
        "collected_at": date.today().isoformat(),
        "source": source,
        "account": {
            "login": me.get("login"),
            "created": me.get("created_at"),
            "followers": me.get("followers"),
        },
        "repos": [
            {
                "name": r["name"],
                "default_branch": r.get("default_branch"),
                "head_sha": r.get("head_sha"),
                "private": r["private"],
                "fork": r["fork"],
                "language": r["language"],
                "size_kb": r["size"],
                "stars": r["stargazers_count"],
                "open_issues": r["open_issues_count"],
                "created": r["created_at"][:10],
                "pushed": r["pushed_at"][:10],
                "archived": r["archived"],
                "description": r["description"],
                "topics": r.get("topics", []),
                "homepage": r.get("homepage") or "",
            }
            for r in repos
        ],
    }
    out_dir = os.path.join(os.path.dirname(__file__), "..", "audit")
    os.makedirs(out_dir, exist_ok=True)
    # суффикс из argv, чтобы не затирать пломбы прошлых описей того же дня
    suffix = sys.argv[1] if len(sys.argv) > 1 else ""
    out_path = os.path.join(out_dir, f"inventory-{date.today().isoformat()}{suffix}.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(inventory, f, ensure_ascii=False, indent=1)
    print(f"repos: {len(inventory['repos'])}  ->  {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
