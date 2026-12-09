#!/usr/bin/env python3
"""Cycle 003 — independent verification of INV-01 (master issue #118).

Auditor: llm-auditor-003 (independent LLM session, own PAT channel via GH_TOKEN).
Re-runs this machine-checkable audit any time:

  python3 execution/master-118/audit/inventory-verify-2026-12-09.py
  (GH_TOKEN must be exported; output lands next to this file as
   inventory-verify-<date>.json)

Checks the 2026-12-07 inventory snapshot against the LIVE GitHub API:
  1. snapshot structural integrity (7 shards, 91 rows, unique names, 40-hex SHAs)
  2. live repo set vs snapshot set (missing/extra)
  3. archived / visibility / fork flag equality
  4. head SHA authenticity: for every drifted repo, prove the captured SHA
     exists in that repo's history (GET /commits/{sha} -> 200)

Private repo names are NEVER written to committed evidence (public repo):
only counts go into the report.
"""
from __future__ import annotations

import hashlib, json, os, re, sys, time, urllib.request
from pathlib import Path

AUD = Path(__file__).resolve().parent
API = "https://api.github.com"
DATE = "2026-12-09"
SNAPSHOT_DATE = "2026-12-07"
SNAPSHOT_SUMMARY = f"inventory-{SNAPSHOT_DATE}.json"
SHARDS = [f"inventory-shard-{i:02d}.json" for i in range(1, 8)]


def api(path: str, token: str):
    req = urllib.request.Request(API + path, headers={
        "Authorization": f"token {token}",
        "Accept": "application/vnd.github+json",
        "User-Agent": "llm-auditor-003",
    })
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.loads(r.read().decode())
        except urllib.error.HTTPError as e:
            if e.code in (403, 429) and attempt < 3:
                time.sleep(3 * (attempt + 1)); continue
            if e.code == 404:
                return None
            raise
        except Exception:
            if attempt < 3:
                time.sleep(2 * (attempt + 1)); continue
            raise


def main() -> int:
    token = os.environ.get("GH_TOKEN", "").strip()
    if not token:
        print("ERROR: export GH_TOKEN first", file=sys.stderr)
        return 2

    # ---------- 1. snapshot integrity ----------
    rows, shard_report = [], []
    for name in SHARDS:
        d = json.loads((AUD / name).read_text())
        shard_report.append({"file": name, "offset": d.get("offset"), "rows": len(d.get("rows", []))})
        rows += d.get("rows", [])

    names = [r["name"] for r in rows]
    dup = sorted({n for n in names if names.count(n) > 1})
    bad_sha = [r["name"] for r in rows if not re.fullmatch(r"[0-9a-f]{40}", r.get("head_sha") or "")]
    dup_sha = sorted({r["head_sha"] for r in rows if sum(1 for x in rows if x["head_sha"] == r["head_sha"]) > 1})
    not_captured = [r["name"] for r in rows if r.get("head_status") != "CAPTURED"]
    archived_snap = sorted(r["name"] for r in rows if r.get("archived"))
    private_snap = sorted(r["name"] for r in rows if r.get("visibility") == "private")
    summary = json.loads((AUD / SNAPSHOT_SUMMARY).read_text())
    digest = hashlib.sha256()
    for f in [SNAPSHOT_SUMMARY] + SHARDS:
        digest.update((AUD / f).read_bytes())

    struct_ok = (len(rows) == 91 and len(set(names)) == 91 and not dup and not bad_sha
                 and not dup_sha and not not_captured and archived_snap == ["universal-agent"]
                 and not private_snap)

    # ---------- 2. live inventory (independent channel) ----------
    me = api("/user", token)
    login = me["login"]
    live, page = [], 1
    while True:
        chunk = api(f"/user/repos?affiliation=owner&per_page=100&page={page}&sort=full_name", token)
        if not chunk:
            break
        live += chunk
        if len(chunk) < 100:
            break
        page += 1

    live_names = {r["full_name"].split("/", 1)[1]: r for r in live}
    snap_names = set(names)
    extra = sorted(set(live_names) - snap_names)
    missing = sorted(snap_names - set(live_names))
    extra_public = [n for n in extra if not live_names[n]["private"]]
    extra_private = [n for n in extra if live_names[n]["private"]]  # counts only

    flag_mismatch = []
    for n in sorted(snap_names & set(live_names)):
        s = next(r for r in rows if r["name"] == n)
        l = live_names[n]
        if bool(s["archived"]) != bool(l["archived"]):
            flag_mismatch.append({"repo": n, "field": "archived", "snapshot": s["archived"], "live": l["archived"]})
        if (s["visibility"] == "private") != bool(l["private"]):
            flag_mismatch.append({"repo": n, "field": "visibility", "snapshot": s["visibility"],
                                  "live": "private" if l["private"] else "public"})

    # ---------- 3. head SHA authenticity + drift ----------
    same, drifted, fabricated, drift_detail = 0, 0, [], []
    for n in sorted(snap_names & set(live_names)):
        s = next(r for r in rows if r["name"] == n)
        l = live_names[n]
        time.sleep(0.12)
        head = api(f"/repos/{l['full_name']}/commits/{l['default_branch']}", token)
        live_sha = head["sha"] if head else None
        if live_sha and live_sha == s["head_sha"]:
            same += 1
        else:
            drifted += 1
            drift_detail.append({"repo": n, "snapshot_sha": s["head_sha"],
                                 "live_sha": live_sha, "snapshot_head_date": s.get("head_date")})
            auth = api(f"/repos/{l['full_name']}/commits/{s['head_sha']}", token)
            if auth is None or auth.get("sha") != s["head_sha"]:
                fabricated.append(n)
            time.sleep(0.12)

    forks_live = sorted(n for n in snap_names & set(live_names) if live_names[n]["fork"])
    fork_mismatch = sorted(set(forks_live) ^ set(summary.get("exceptions", {}).get("verified_forks", [])))

    fail_reasons = []
    if not struct_ok: fail_reasons.append("snapshot structure invalid")
    if missing: fail_reasons.append(f"missing from live: {missing}")
    if fabricated: fail_reasons.append(f"fabricated head SHAs: {fabricated}")
    if flag_mismatch: fail_reasons.append(f"flag mismatches: {flag_mismatch}")
    if fork_mismatch: fail_reasons.append(f"fork mismatch: {fork_mismatch}")
    verdict = "PASS" if not fail_reasons else "FAIL"

    result = {
        "audit": "INV-01 independent verification (cycle 003)",
        "date": DATE,
        "snapshot_date": SNAPSHOT_DATE,
        "auditor": "llm-auditor-003",
        "independent_channel": f"PAT listing GET /user/repos?affiliation=owner (authenticated as {login}); "
                               f"worker channel on {SNAPSHOT_DATE} was a GitHub App listing",
        "snapshot_content_sha256": digest.hexdigest(),
        "snapshot_checks": {
            "shard_files": len(SHARDS), "rows_total": len(rows), "unique_names": len(set(names)),
            "duplicate_names": dup, "head_sha_format_violations": bad_sha,
            "duplicate_head_shas": dup_sha, "rows_not_captured": not_captured,
            "archived_set": archived_snap, "private_set_in_snapshot": private_snap,
            "summary_counts": summary.get("counts"),
        },
        "snapshot_structure_ok": struct_ok,
        "live_inventory": {
            "authenticated_login": login,
            "live_total": len(live),
            "missing_from_live": missing,
            "extra_vs_snapshot_total": len(extra),
            "extra_public": extra_public,
            "extra_private_count": len(extra_private),
            "extra_private_names_committed": False,
            "flag_mismatches": flag_mismatch,
            "fork_flag_mismatch": fork_mismatch,
        },
        "head_sha": {
            "identical_to_live": same,
            "drifted_since_snapshot": drifted,
            "fabricated_or_unverifiable": fabricated,
            "drift_expected_reason": "pentad ticks and wave commits pushed after "
                                     f"{SNAPSHOT_DATE}; drift proves the snapshot is time-anchored, not invented",
        },
        "verdict": verdict,
        "fail_reasons": fail_reasons,
        "drift_detail": drift_detail,
    }
    out = AUD / f"inventory-verify-{DATE}.json"
    out.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({k: result[k] for k in ("verdict", "fail_reasons", "snapshot_content_sha256")}, ensure_ascii=False))
    print(json.dumps(result["live_inventory"], ensure_ascii=False, indent=2)[:600])
    print(f"head_sha: same={same} drifted={drifted} fabricated={len(fabricated)}")
    return 0 if verdict == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
