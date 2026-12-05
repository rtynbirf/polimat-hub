#!/usr/bin/env python3
"""Offline tests for account_organism_gate.py."""
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("account_organism_gate", ROOT / "tools" / "account_organism_gate.py")
GATE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(GATE)


class AccountOrganismGateTests(unittest.TestCase):
    def setUp(self):
        self.inventory = {"collected_at": "2026-12-05", "repos": [
            {"name": "alpha", "archived": False},
            {"name": "beta", "archived": False},
            {"name": "old", "archived": True},
        ]}
        self.index = {"owner": "rtynbirf", "projects": [
            {"id": "alpha", "status": "ACTIVE", "ref": "a" * 40, "description": "A"},
            {"id": "beta", "status": "ACTIVE", "ref": "b" * 40, "description": "B"},
        ]}

    def test_exact_membership_passes_and_archived_is_excluded_from_ssot(self):
        report = GATE.audit(self.inventory, self.index, ["alpha", "beta", "old"])
        self.assertEqual(report["verdict"], "PASS")
        self.assertEqual(report["counts"]["live_active"], 2)
        self.assertEqual(report["counts"]["live_archived"], 1)

    def test_missing_active_repo_is_drift(self):
        report = GATE.audit(self.inventory, self.index, ["alpha", "beta", "old"])
        self.index["projects"].pop()
        report = GATE.audit(self.inventory, self.index, ["alpha", "beta", "old"])
        self.assertEqual(report["findings"]["live_missing_from_index"], ["beta"])
        self.assertEqual(report["verdict"], "DRIFT")

    def test_unknown_relationships_are_not_inferred(self):
        report = GATE.audit(self.inventory, self.index, ["alpha", "beta", "old"])
        self.assertIn("unknown", report["policy"]["unknown_relations"])

    def test_duplicates_are_reported(self):
        report = GATE.audit(self.inventory, self.index, ["alpha", "alpha", "beta", "old"])
        self.assertEqual(report["findings"]["duplicate_matrix_names"], ["alpha"])

    def test_matrix_parser_uses_repository_column(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "matrix.md"
            path.write_text("# Matrix\n| # | Repository | Domain |\n|---:|---|---|\n| 1 | `alpha` | SYSTEM |\n", encoding="utf-8")
            self.assertEqual(GATE.matrix_names(str(path)), ["alpha"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
