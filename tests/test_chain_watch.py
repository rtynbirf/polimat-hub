#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Hermetic tests for СВЯЗЬ-СТРАЖ (tools/chain_watch.py).

No network: api_fetch / web_fetch are monkeypatched with canned responses.
Covers: intact chain; stale producer; missing artifact; count mismatch;
orphan producer (no consumer reference); deploy SHA behind with matching
content (DEGRADED); probe mismatch (BROKEN); failed deploy status (BROKEN);
API failure (UNKNOWN, honest — не FALSE); runtime none (NOT_APPLICABLE);
date-only timestamps; MD report; deduped sirena (open/update/close).
"""
import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("chain_watch", ROOT / "tools" / "chain_watch.py")
CW = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CW)

NOW = "2026-12-09T12:00:00Z"
_NOW_DT = __import__("datetime").datetime(2026, 12, 9, 12, 0, 0,
                                          tzinfo=__import__("datetime").timezone.utc)


class FakeTransport:
    def __init__(self):
        self.api_map = {}   # path -> (payload, raw) or HTTP code int
        self.web_map = {}   # url -> bytes or None
        self.issues = []    # captured issue calls: (method, path, payload)

    def api(self, path, token=None):
        for key, val in self.api_map.items():
            if path.startswith(key):
                if isinstance(val, int):
                    return {"__http_error__": val, "__url__": path}, None
                return val, json.dumps(val)
        return {"__http_error__": 404, "__url__": path}, None

    def web(self, url):
        return self.web_map.get(url)

    def issue(self, method, path, token, payload=None):
        self.issues.append((method, path, payload))
        if method == "GET" and path.startswith("/repos/x/y/issues?state=open"):
            return [i for i in getattr(self, "open_issues", [])]
        if method == "POST" and path == "/repos/x/y/issues":
            return {"number": 77}
        if method == "POST" and path.endswith("/comments"):
            return {"id": 1}
        return {"number": 77}


def content_obj(body: bytes, sha="blobsha"):
    return {"sha": sha, "content": __import__("base64").b64encode(body).decode()}


def fake(base_ts=NOW):
    f = FakeTransport()
    return f


class SvyazStrazhTests(unittest.TestCase):
    def setUp(self):
        self.f = FakeTransport()
        CW.api_fetch = self.f.api
        CW.web_fetch = self.f.web
        CW.issue_call = self.f.issue
        # Урок 2026-12-13 (СМОУК-СТРАЖ красный на main с 11.12, P0 «красные CI»
        # issue #118): NOW был захардкожен в фикстурах, а инструмент меряет
        # свежесть реальными часами — 11.12 фикстуры состарились за
        # max_age_hours:24 и 6 тестов легли («STALE» != «INTACT»).
        # Герметичность: время инструмента заморожено на NOW — тест не зависит
        # от календаря, ассерты не тронуты.
        self._orig_now = CW.now
        CW.now = lambda: _NOW_DT
        self.addCleanup(setattr, CW, "now", self._orig_now)

    # ---- helpers -------------------------------------------------------
    def chain(self, **over):
        c = {
            "id": "t-chain", "title": "test",
            "producer": {"repo": "x/y", "branch": "main", "path": "data.json",
                         "ts_field": "generated_at", "max_age_hours": 24,
                         "consistency": {"live": "users_public_repos", "artifact_json_path": "public.repos"}},
            "app": [{"repo": "x/y", "branch": "main", "files": ["index.html"], "must_contain": "data.json"}],
            "runtime": {"kind": "deploy", "repo": "x/y", "branch": "main",
                        "probes": [{"path": "data.json", "url": "https://pub/data.json"}]},
        }
        c.update(over)
        return c

    def prime_intact(self, f=None):
        f = f or self.f
        art = json.dumps({"generated_at": NOW, "public": {"repos": 41}}).encode()
        f.api_map["/repos/x/y/contents/data.json"] = content_obj(art)
        f.api_map["/users/rtynbirf"] = {"public_repos": 41}
        f.api_map["/repos/x/y/contents/index.html"] = content_obj(b"<script src='data.json'>")
        f.api_map["/repos/x/y/commits/main"] = {"sha": "h" * 40}
        f.api_map["/repos/x/y/deployments?environment=github-pages"] = [{"id": 5, "sha": "h" * 40, "created_at": NOW}]
        f.api_map["/repos/x/y/deployments/5/statuses"] = [{"state": "success"}]
        f.api_map["/repos/x/y/commits?path=data.json"] = [{"commit": {"committer": {"date": NOW}}}]
        f.web_map["https://pub/data.json"] = art

    def verdict_of(self, chain):
        return CW.run_chain(chain, "tok")

    # ---- cases ---------------------------------------------------------
    def test_intact_chain(self):
        self.prime_intact()
        r = self.verdict_of(self.chain())
        self.assertEqual(r["verdict"], "INTACT")

    def test_stale_producer(self):
        self.prime_intact()
        old = json.dumps({"generated_at": "2026-12-01T00:00:00Z", "public": {"repos": 41}}).encode()
        self.f.api_map["/repos/x/y/contents/data.json"] = content_obj(old)
        r = self.verdict_of(self.chain())
        self.assertEqual(r["verdict"], "STALE")

    def test_missing_artifact_is_broken(self):
        self.f.api_map["/users/rtynbirf"] = {"public_repos": 41}
        r = self.verdict_of(self.chain())
        self.assertEqual(r["verdict"], "BROKEN")
        self.assertEqual(r["links"][0]["state"], "BROKEN")

    def test_count_mismatch_is_broken(self):
        self.prime_intact()
        art = json.dumps({"generated_at": NOW, "public": {"repos": 39}}).encode()
        self.f.api_map["/repos/x/y/contents/data.json"] = content_obj(art)
        r = self.verdict_of(self.chain())
        self.assertEqual(r["verdict"], "BROKEN")
        self.assertIn("count mismatch", r["links"][0]["reason"])

    def test_orphan_producer_broken(self):
        self.prime_intact()
        self.f.api_map["/repos/x/y/contents/index.html"] = content_obj(b"<p>no refs here</p>")
        r = self.verdict_of(self.chain())
        self.assertEqual(r["verdict"], "BROKEN")
        link = [l for l in r["links"] if l["kind"] == "consumer_reference"][0]
        self.assertIn("orphan producer", link["reason"])

    def test_deploy_sha_behind_but_content_current_is_degraded(self):
        self.prime_intact()
        self.f.api_map["/repos/x/y/deployments?environment=github-pages"] = [{"id": 5, "sha": "a" * 40, "created_at": NOW}]
        self.f.api_map["/repos/x/y/compare/" + "a" * 40 + "..." + "h" * 40] = {"ahead_by": 3}
        r = self.verdict_of(self.chain())
        self.assertEqual(r["verdict"], "DEGRADED")
        link = [l for l in r["links"] if l["kind"] == "runtime_deploy"][0]
        self.assertEqual(link["head_ahead_by"], 3)
        self.assertEqual(link["probes"][0]["state"], "MATCH")

    def test_probe_mismatch_is_broken(self):
        self.prime_intact()
        self.f.api_map["/repos/x/y/deployments?environment=github-pages"] = [{"id": 5, "sha": "a" * 40, "created_at": NOW}]
        self.f.web_map["https://pub/data.json"] = b"stale published bytes"
        r = self.verdict_of(self.chain())
        self.assertEqual(r["verdict"], "BROKEN")
        self.assertIn("diverges", r["links"][-1]["reason"])

    def test_failed_deploy_status_is_broken(self):
        self.prime_intact()
        self.f.api_map["/repos/x/y/deployments/5/statuses"] = [{"state": "failure"}]
        r = self.verdict_of(self.chain())
        self.assertEqual(r["verdict"], "BROKEN")

    def test_api_failure_is_unknown_not_false(self):
        self.f.api_map["/repos/x/y/contents/data.json"] = 502
        r = self.verdict_of(self.chain(app=[], runtime={"kind": "none"}))
        self.assertEqual(r["links"][0]["state"], "UNKNOWN")
        self.assertEqual(r["verdict"], "UNKNOWN")

    def test_runtime_none_is_not_applicable(self):
        self.prime_intact()
        r = self.verdict_of(self.chain(runtime={"kind": "none"}))
        self.assertEqual(r["verdict"], "INTACT")
        self.assertEqual(r["links"][-1]["state"], "NOT_APPLICABLE")

    def test_date_only_timestamp_parses(self):
        ts = CW.parse_ts("2026-12-09")
        self.assertIsNotNone(ts)
        self.assertEqual(ts.strftime("%Y-%m-%d"), "2026-12-09")
        self.assertIsNone(CW.parse_ts("garbage"))

    def test_overall_state_and_exit_semantics(self):
        spec = {"chains": [self.chain()]}
        self.prime_intact()
        state = CW.build_state(spec, "tok")
        self.assertTrue(state["chain_ok"])
        self.assertEqual(state["overall"], "INTACT")
        md = CW.render_md(state)
        self.assertIn("t-chain", md)

    def test_sirena_dedup_open_update_close(self):
        state_open = {"generated_at": NOW, "watch_head": "h" * 40,
                      "chains": [{"id": "c1", "verdict": "BROKEN", "links": [{"state": "BROKEN", "reason": "x"}]},
                                 {"id": "c2", "verdict": "INTACT", "links": []}]}
        # no existing issue -> open
        res = CW.sirena(state_open, "tok", "x/y")
        self.assertEqual(res["action"], "opened")
        self.assertTrue(any(m == "POST" for m, _, _ in self.f.issues))
        # existing issue -> update (history appended)
        self.f.issues.clear()
        self.f.open_issues = [{"number": 77, "title": "[СВЯЗЬ-СТРАЖ] потеря связи: c1",
                               "body": "old top\n---\n**Журнал прогонов**\n- 2026-12-09T00:00:00Z: c1=INTACT"}]
        res = CW.sirena(state_open, "tok", "x/y")
        self.assertEqual(res["action"], "updated")
        patch = [p for m, _, p in self.f.issues if m == "PATCH" and p][0]
        self.assertIn("c1=BROKEN", patch["body"])
        self.assertIn("c1=INTACT", patch["body"])  # history preserved
        # unchanged broken-set -> silence (no PATCH, no notification spam)
        self.f.issues.clear()
        self.f.open_issues = [{"number": 77, "title": "[СВЯЗЬ-СТРАЖ] потеря связи: c1",
                               "body": "top\n---\n**Журнал прогонов**\n- 2026-12-09T12:00:00Z: c1=BROKEN, c2=INTACT"}]
        res = CW.sirena(state_open, "tok", "x/y")
        self.assertEqual(res["action"], "unchanged")
        self.assertFalse(any(m == "PATCH" for m, _, _ in self.f.issues))
        # all intact -> comment + close
        self.f.issues.clear()
        state_ok = {"generated_at": NOW, "watch_head": "h" * 40,
                    "chains": [{"id": "c1", "verdict": "INTACT", "links": []}]}
        res = CW.sirena(state_ok, "tok", "x/y")
        self.assertEqual(res["action"], "closed")

    def test_projection_stamp_stale_detected(self):
        prod_art = json.dumps({"generated_at": "2026-12-08T17:14:35Z"}).encode()
        self.f.api_map["/repos/x/k/contents/karta.json"] = content_obj(prod_art)
        self.f.api_map["/repos/x/k/commits?path=karta.json"] = (
            [{"commit": {"committer": {"date": "2026-12-08T17:14:35Z"}}}], None)
        md = "# KARTA\n> сгенерировано `2026-11-29T12:08:57Z` скриптом\n".encode("utf-8")
        self.f.api_map["/repos/x/k/contents/karta.md"] = content_obj(md)
        chain = {"id": "k", "title": "k", "producer": {"repo": "x/k", "branch": "main",
                 "path": "karta.json", "ts_field": "generated_at", "max_age_hours": 36},
                 "app": [{"kind": "projection_stamp", "repo": "x/k", "branch": "main", "path": "karta.md",
                          "stamp_regex": r"сгенерировано `([0-9T:.\-]+Z)`"}],
                 "runtime": {"kind": "none"}}
        r = CW.run_chain(chain, "tok")
        self.assertEqual(r["verdict"], "STALE")
        link = [l for l in r["links"] if l["kind"] == "projection_stamp"][0]
        self.assertGreater(link["delta_hours"], 24)


if __name__ == "__main__":
    unittest.main()
