#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Регресс-тесты false-green pentad (polimat-hub#118, прогоны 52922668127/63c1783).

Ловят класс дефекта: маскировка `|| echo "наблюдение не состоялось"` превращала
любой ненулевой exit тика (TAMPERED-цепь, сбой сети) в зелёный job. Здесь:
  1) порванная цепь -> тик fail-closed (код 3), журнал НЕ дополняется;
  2) целая цепь -> тик штатно пишет (код 0/2), цепь остаётся непрерывной;
  3) workflow больше не содержит exit-маскировки и различает коды 0/2.
Герметично: локальный http-сервер как источник наблюдения, сеть не нужна."""
import http.server
import json
import os
import subprocess
import sys
import tempfile
import threading
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PENTAD = os.path.join(ROOT, "pentad", "pentad.py")
WF = os.path.join(ROOT, ".github", "workflows", "pentad.yml")
sys.path.insert(0, os.path.join(ROOT, "pentad"))
import pentad as _p  # noqa: E402 — seeding тем же движком, что и орган


def _seed(path):
    _p.append(path, {"type": "различение", "t": "2026-01-01T00:00:00Z", "src": "test",
                     "data": {"gaps": ["g1"]}, "note": "fixture"})


class _Obs(http.server.BaseHTTPRequestHandler):
    payload = {"pushed_at": "2026-12-31T00:00:00Z", "default_branch": "main",
               "archived": False, "size": 1}

    def do_GET(self):
        body = json.dumps(self.payload).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *a):
        pass


class PentadGuard(unittest.TestCase):
    def _serve(self):
        srv = http.server.HTTPServer(("127.0.0.1", 0), _Obs)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        self.addCleanup(srv.shutdown)
        return f"http://127.0.0.1:{srv.server_address[1]}/repos/rtynbirf/polimat-hub"

    def _tick(self, ledger, url, emit):
        return subprocess.run(
            [sys.executable, PENTAD, "--tick", ledger, "--observe", url, "--emit", emit],
            capture_output=True, text=True, timeout=60)

    def test_порванная_цепь_fail_closed_без_дозаписи(self):
        with tempfile.TemporaryDirectory() as tmp:
            led = os.path.join(tmp, "ledger.jsonl")
            _seed(led)
            rec = json.loads(open(led, encoding="utf-8").read().splitlines()[0])
            rec["data"]["gaps"] = ["ПОДМЕНА"]  # рвём печать, h не пересчитан
            with open(led, "w", encoding="utf-8") as f:
                f.write(json.dumps(rec, sort_keys=True, ensure_ascii=False) + "\n")
            before = open(led, encoding="utf-8").read()
            r = self._tick(led, self._serve(), os.path.join(tmp, "state.json"))
            self.assertEqual(r.returncode, 3, f"ожидался fail-closed код 3: {r.stderr[-300:]}")
            self.assertEqual(open(led, encoding="utf-8").read(), before,
                             "fail-closed тик не имеет права дополнять журнал")
            self.assertFalse(os.path.exists(os.path.join(tmp, "state.json")),
                             "fail-closed тик не имеет права переписывать состояние")

    def test_целая_цепь_тик_штатно_дописывает(self):
        with tempfile.TemporaryDirectory() as tmp:
            led = os.path.join(tmp, "ledger.jsonl")
            _seed(led)
            r = self._tick(led, self._serve(), os.path.join(tmp, "state.json"))
            self.assertIn(r.returncode, (0, 2), f"штатные коды тика 0/2: {r.stderr[-300:]}")
            after = [json.loads(l) for l in open(led, encoding="utf-8") if l.strip()]
            self.assertEqual(len(after), 2, "наблюдение обязано дописаться на целой цепи")
            self.assertTrue(_p.verify_chain(after)[0], "цепь после штатного тика непрерывна")

    def test_workflow_без_маскировки_exit(self):
        wf = open(WF, encoding="utf-8").read()
        code = [l for l in wf.splitlines() if not l.lstrip().startswith("#")]
        masked = [l.strip() for l in code if "--tick" in l and "||" in l]
        self.assertFalse(masked, f"строка тика снова глотает красный: {masked}")

    def test_workflow_различает_штатные_коды(self):
        wf = open(WF, encoding="utf-8").read()
        self.assertRegex(wf, r"rc=\$\?", "workflow обязан ловить код тика в rc")
        self.assertRegex(wf, r"-ne 0.*-ne 2",
                         "workflow обязан пропускать штатные 0/2 и ронять прочее")
        self.assertIn('exit "$rc"', wf, "нечестный код обязан ронять job тем же кодом")


if __name__ == "__main__":
    unittest.main(verbosity=1)
