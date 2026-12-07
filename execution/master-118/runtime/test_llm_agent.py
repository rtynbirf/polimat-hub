#!/usr/bin/env python3
"""Hermetic unit tests for llm_agent.py (stdlib only, no network)."""
import hashlib
import json
import os
import shutil
import subprocess
import tempfile
import time
import unittest

import llm_agent


def run_git(*args):
    return subprocess.run(["git", *args], check=True, capture_output=True, text=True)


class TestLLMAgent(unittest.TestCase):
    def setUp(self):
        self.original_cwd = os.getcwd()
        self.temp_dir = tempfile.mkdtemp()
        self.git_repo = tempfile.mkdtemp()
        os.chdir(self.git_repo)
        run_git("init")
        run_git("config", "user.email", "test@example.com")
        run_git("config", "user.name", "Test User")
        with open("initial.txt", "w") as f:
            f.write("initial content\n")
        run_git("add", ".")
        run_git("commit", "-m", "initial commit")

    def tearDown(self):
        os.chdir(self.original_cwd)
        for path in ("temp_dir", "git_repo"):
            d = getattr(self, path, None)
            if d and os.path.isdir(d):
                shutil.rmtree(d, ignore_errors=True)

    # --- pure functions -------------------------------------------------

    def test_extract_diff_fenced_block_returns_body(self):
        text = "preamble\n```diff\n--- a/file.txt\n+++ b/file.txt\n@@ -1 +1 @@\n-old\n+new\n```\ntrailer"
        # TODO-ASSERT: llm_agent.extract_diff(text) equals the fenced body
        #              "--- a/file.txt\n+++ b/file.txt\n@@ -1 +1 @@\n-old\n+new" (no trailing newline)
        self.assertEqual(
            llm_agent.extract_diff(text),
            "--- a/file.txt\n+++ b/file.txt\n@@ -1 +1 @@\n-old\n+new"
        )

    def test_extract_diff_raw_unified_diff_returned_stripped(self):
        text = "--- a/file.txt\n+++ b/file.txt\n@@ -1 +1 @@\n-old\n+new\n"
        # TODO-ASSERT: extract_diff returns the text stripped of the trailing newline
        self.assertEqual(
            llm_agent.extract_diff(text),
            "--- a/file.txt\n+++ b/file.txt\n@@ -1 +1 @@\n-old\n+new"
        )

    def test_extract_diff_garbage_raises_value_error(self):
        # TODO-ASSERT: extract_diff("no diff here") raises ValueError
        with self.assertRaises(ValueError):
            llm_agent.extract_diff("no diff here")

    def test_diff_protected_catches_a_prefix_and_devnull_ignored(self):
        d1 = "--- a/CODEOWNERS\n+++ b/CODEOWNERS\n@@ -1 +1 @@\n-old\n+new\n"
        d2 = "--- /dev/null\n+++ b/.github/workflows/x.yml\n@@ -0,0 +1 @@\n+on\n"
        d3 = "--- /dev/null\n+++ b/execution/master-118/runtime/x.py\n@@ -0,0+1 @@\n+ok\n"
        # TODO-ASSERT: diff_protected(d1) == ["b/CODEOWNERS" stripped of b/ -> "CODEOWNERS"]
        # TODO-ASSERT: diff_protected(d2) == [".github/workflows/x.yml"]
        # TODO-ASSERT: diff_protected(d3) == []
        self.assertEqual(llm_agent.diff_protected(d1), ["CODEOWNERS"])
        self.assertEqual(llm_agent.diff_protected(d2), [".github/workflows/x.yml"])
        self.assertEqual(llm_agent.diff_protected(d3), [])

    # --- chat_with_retries ----------------------------------------------

    def test_chat_with_retries_retries_on_5xx_then_succeeds(self):
        cfg = {"base_url": "https://fake.local/v1", "model": "m", "api_key": "test-key-123"}
        calls = {"n": 0}
        def fake(base_url, model, api_key, messages, timeout=120):
            calls["n"] += 1
            if calls["n"] == 1:
                raise RuntimeError("HTTP 503")
            return {"choices": [{"message": {"content": "hi"}}]}
        saved_t, saved_s = llm_agent.transport, llm_agent.time.sleep
        llm_agent.transport, llm_agent.time.sleep = fake, lambda s: None
        try:
            # TODO-ASSERT: chat_with_retries([], cfg, attempts=3) returns "hi"
            # TODO-ASSERT: calls["n"] == 2
            self.assertEqual(llm_agent.chat_with_retries([], cfg, attempts=3), "hi")
            self.assertEqual(calls["n"], 2)
        finally:
            llm_agent.transport, llm_agent.time.sleep = saved_t, saved_s

    def test_chat_with_retries_raises_after_attempts(self):
        cfg = {"base_url": "https://fake.local/v1", "model": "m", "api_key": "test-key-123"}
        calls = {"n": 0}
        def fake(base_url, model, api_key, messages, timeout=120):
            calls["n"] += 1
            raise RuntimeError("URL error: no route")
        saved_t, saved_s = llm_agent.transport, llm_agent.time.sleep
        llm_agent.transport, llm_agent.time.sleep = fake, lambda s: None
        try:
            # TODO-ASSERT: chat_with_retries([], cfg, attempts=3) raises RuntimeError("URL error: no route")
            # TODO-ASSERT: calls["n"] == 3
            with self.assertRaises(RuntimeError) as ctx:
                llm_agent.chat_with_retries([], cfg, attempts=3)
            self.assertEqual(str(ctx.exception), "URL error: no route")
            self.assertEqual(calls["n"], 3)
        finally:
            llm_agent.transport, llm_agent.time.sleep = saved_t, saved_s

    # --- run_rounds (cwd is the temp git repo) ---------------------------

    def test_run_rounds_happy_path_two_test_rounds(self):
        cfg = {"base_url": "https://fake.local/v1", "model": "m", "api_key": "test-key-123"}
        def fake(base_url, model, api_key, messages, timeout=120):
            last = messages[-1]["content"]
            if "Previous diff failed" not in last:
                body = "--- /dev/null\n+++ b/hello.txt\n@@ -0,0 +1 @@\n+v1"
            else:
                body = "--- a/hello.txt\n+++ b/hello.txt\n@@ -1 +1 @@\n-v1\n+v2"
            return {"choices": [{"message": {"content": "```diff\n" + body + "\n```"}}]}
        saved_t, saved_s = llm_agent.transport, llm_agent.time.sleep
        llm_agent.transport, llm_agent.time.sleep = fake, lambda s: None
        try:
            result = llm_agent.run_rounds(
                "create hello.txt", cfg, self.temp_dir, rounds=3,
                test_cmd="python3 -c \"import sys; sys.exit(0 if open('hello.txt').read().strip()=='v2' else 1)\"")
            # TODO-ASSERT: result["ok"] is True and result["rounds_used"] == 2
            # TODO-ASSERT: state.json exists in self.temp_dir; round-1-test.log exists
            # TODO-ASSERT: result["patch_sha256"] is a 64-char hex digest
            # TODO-ASSERT: no file under self.temp_dir contains "test-key-123"
            self.assertTrue(result["ok"])
            self.assertEqual(result["rounds_used"], 2)
            self.assertTrue(os.path.exists(os.path.join(self.temp_dir, "state.json")))
            self.assertTrue(os.path.exists(os.path.join(self.temp_dir, "round-1-test.log")))
            self.assertEqual(len(result["patch_sha256"]), 64)
            self.assertTrue(all("test-key-123" not in open(f, "r").read() 
                              for f in [os.path.join(self.temp_dir, p) 
                                      for p in os.listdir(self.temp_dir)]))
        finally:
            llm_agent.transport, llm_agent.time.sleep = saved_t, saved_s

    def test_run_rounds_apply_failure_is_fed_back(self):
        cfg = {"base_url": "https://fake.local/v1", "model": "m", "api_key": "test-key-123"}
        def fake(base_url, model, api_key, messages, timeout=120):
            last = messages[-1]["content"]
            if "Previous diff failed" not in last:
                body = "--- a/nonexistent.txt\n+++ b/nonexistent.txt\n@@ -1 +1 @@\n-old\n+new"
            else:
                body = "--- /dev/null\n+++ b/fixed.txt\n@@ -0,0 +1 @@\n+fixed"
            return {"choices": [{"message": {"content": "```diff\n" + body + "\n```"}}]}
        saved_t, saved_s = llm_agent.transport, llm_agent.time.sleep
        llm_agent.transport, llm_agent.time.sleep = fake, lambda s: None
        try:
            result = llm_agent.run_rounds("create fixed.txt", cfg, self.temp_dir, rounds=3, test_cmd="true")
            # TODO-ASSERT: result["ok"] is True and result["rounds_used"] == 2
            # TODO-ASSERT: round-2-request.json in self.temp_dir has some message containing "Previous diff failed"
            self.assertTrue(result["ok"])
            self.assertEqual(result["rounds_used"], 2)
            with open(os.path.join(self.temp_dir, "round-2-request.json"), "r") as f:
                data = json.load(f)
                self.assertTrue(any("Previous diff failed" in msg["content"] for msg in data["messages"]))
        finally:
            llm_agent.transport, llm_agent.time.sleep = saved_t, saved_s

    def test_run_rounds_refuses_protected_paths_before_apply(self):
        cfg = {"base_url": "https://fake.local/v1", "model": "m", "api_key": "test-key-123"}
        def fake(base_url, model, api_key, messages, timeout=120):
            body = "--- /dev/null\n+++ b/.github/workflows/inject.yml\n@@ -0,0 +1 @@\n+on"
            return {"choices": [{"message": {"content": "```diff\n" + body + "\n```"}}]}
        saved_t, saved_s = llm_agent.transport, llm_agent.time.sleep
        llm_agent.transport, llm_agent.time.sleep = fake, lambda s: None
        try:
            result = llm_agent.run_rounds("inject workflow", cfg, self.temp_dir, rounds=1, test_cmd="true")
            # TODO-ASSERT: result["ok"] is False and "Protected paths hit" in (result["error"] or "")
            # TODO-ASSERT: run_git("status", "--porcelain").stdout.strip() == "" (nothing was applied)
            self.assertFalse(result["ok"])
            self.assertTrue("Protected paths hit" in result["error"])
            self.assertEqual(run_git("status", "--porcelain").stdout.strip(), "")
        finally:
            llm_agent.transport, llm_agent.time.sleep = saved_t, saved_s


if __name__ == "__main__":
    unittest.main()