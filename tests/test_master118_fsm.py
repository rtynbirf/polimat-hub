#!/usr/bin/env python3
"""Tests for the master-118 read-only task FSM."""
import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("master118_fsm", ROOT / "tools" / "master118_fsm.py")
FSM = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(FSM)


class Master118FSMTests(unittest.TestCase):
    def setUp(self):
        self.manifest = {
            "master_issue": "https://github.com/rtynbirf/polimat-hub/issues/118",
            "initiative_status": "NOT_DONE",
            "tasks": [
                {"id": "AAA-01", "title": "first", "repo": "alpha", "status": "READY",
                 "depends_on": [], "human_gate": False},
                {"id": "BBB-01", "title": "second", "repo": "beta", "status": "READY",
                 "depends_on": ["AAA-01"], "human_gate": False},
                {"id": "CCC-01", "title": "human", "repo": "gamma", "status": "READY",
                 "depends_on": [], "human_gate": True},
            ],
        }

    def test_only_dependency_clear_tasks_are_eligible(self):
        result = FSM.snapshot(self.manifest)
        self.assertEqual(result["eligible_to_claim"], ["AAA-01"])
        self.assertEqual(result["waiting"], [
            {"id": "BBB-01", "waiting_for": ["AAA-01"]},
            {"id": "CCC-01", "waiting_for": ["HUMAN_APPROVAL"]},
        ])

    def test_completed_dependency_unlocks_next_task(self):
        self.manifest["tasks"][0]["status"] = "DONE"
        self.assertEqual(FSM.snapshot(self.manifest)["eligible_to_claim"], ["BBB-01"])

    def test_unknown_dependency_is_rejected(self):
        self.manifest["tasks"][0]["depends_on"] = ["MISSING-01"]
        self.assertTrue(any("unknown dependency" in e for e in FSM.validate(self.manifest)))

    def test_cycle_is_rejected(self):
        self.manifest["tasks"][0]["depends_on"] = ["BBB-01"]
        self.assertTrue(any("cycle" in e for e in FSM.validate(self.manifest)))

    def test_invalid_state_is_rejected(self):
        self.manifest["tasks"][0]["status"] = "MAGIC"
        self.assertTrue(any("invalid state" in e for e in FSM.validate(self.manifest)))

    def test_manifest_stays_not_done(self):
        self.assertEqual(FSM.snapshot(self.manifest)["initiative_status"], "NOT_DONE")


if __name__ == "__main__":
    unittest.main(verbosity=2)
