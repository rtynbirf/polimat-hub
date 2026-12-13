#!/usr/bin/env python3
import unittest

from tools.difference_engine import (
    append_event, membrane_verdict, project_latest, validate_transition, verify_ledger,
)


def fact_event():
    return {
        "transition_id": "T-001",
        "schema_version": "0.1",
        "actor": {"id": "agent-a", "role": "executor"},
        "scope": {"domain": "test", "boundary": "single-run"},
        "difference": {"observed": "A != B", "source": "fixture"},
        "inquiry": {"question": "Did the transformation preserve relation R?", "falsifier": "counterexample"},
        "before_ref": {"uri": "fixture:before", "sha256": "a" * 64},
        "evidence_refs": [{"uri": "fixture:evidence", "sha256": "b" * 64}],
        "verification": {"method": "independent fixture check", "result": "SUPPORTED"},
        "verdict": "VERDICT_FACT",
        "residue": {"unknown": ["semantic scope beyond fixture"], "alternatives": ["B2"]},
    }


class DifferenceEngineTests(unittest.TestCase):
    def test_valid_fact_transition(self):
        self.assertEqual(validate_transition(fact_event()), [])

    def test_fact_cannot_close_without_evidence(self):
        event = fact_event()
        event["evidence_refs"] = []
        self.assertTrue(any("evidence_refs" in e for e in validate_transition(event)))

    def test_fact_cannot_close_without_residue(self):
        event = fact_event()
        event["residue"] = {}
        self.assertTrue(any("residue" in e for e in validate_transition(event)))

    def test_decision_is_not_fact(self):
        event = fact_event()
        event.update({
            "verdict": "VERDICT_DECISION",
            "authority": {"actor": "human", "mandate": "fixture"},
            "alternatives": ["A", "B"],
            "review_condition": "new evidence arrives",
        })
        self.assertEqual(validate_transition(event), [])

    def test_question_must_have_falsifier_and_derivation(self):
        event = fact_event()
        event.update({
            "verdict": "QUESTION_REGISTERED",
            "next_question": {
                "question_id": "Q-1", "text": "What changes if scope S expands?",
                "derived_from": ["T-001"], "falsifier": "measured counterexample",
            },
        })
        self.assertEqual(validate_transition(event), [])

    def test_question_without_falsifier_is_rejected(self):
        event = fact_event()
        event.update({
            "verdict": "QUESTION_REGISTERED",
            "next_question": {"question_id": "Q-1", "text": "Why?", "derived_from": ["T-001"]},
        })
        self.assertTrue(any("falsifier" in e for e in validate_transition(event)))

    def test_membrane_preserves_unknown(self):
        verdict, reasons = membrane_verdict({
            "origin": True, "integrity": True, "evidence": True,
            "independence": None, "authority": True,
        })
        self.assertEqual(verdict, "HOLD_FOR_EVIDENCE")
        self.assertEqual(reasons, ["independence: UNKNOWN"])

    def test_membrane_rejects_at_exact_failed_gate(self):
        verdict, reasons = membrane_verdict({
            "origin": True, "integrity": False, "evidence": True,
            "independence": True, "authority": True,
        })
        self.assertEqual(verdict, "REJECT_WITH_REASON")
        self.assertEqual(reasons, ["integrity: failed"])

    def test_hash_chain_round_trip(self):
        ledger = []
        append_event(ledger, fact_event())
        second = fact_event()
        second["transition_id"] = "T-002"
        append_event(ledger, second)
        self.assertEqual(verify_ledger(ledger), (True, []))
        self.assertEqual(len(project_latest(ledger)), 2)

    def test_tampering_is_detected(self):
        ledger = []
        append_event(ledger, fact_event())
        ledger[0]["event"]["difference"]["observed"] = "rewritten"
        ok, errors = verify_ledger(ledger)
        self.assertFalse(ok)
        self.assertTrue(any("event_hash" in e for e in errors))


    def test_membrane_does_not_accept_non_boolean_gate(self):
        verdict, reasons = membrane_verdict({
            "origin": True, "integrity": "true", "evidence": True,
            "independence": True, "authority": True,
        })
        self.assertEqual(verdict, "HOLD_FOR_EVIDENCE")
        self.assertEqual(reasons, ["integrity: UNKNOWN"])

    def test_append_snapshots_caller_event(self):
        ledger = []
        event = fact_event()
        append_event(ledger, event)
        event["difference"]["observed"] = "mutated after append"
        self.assertEqual(ledger[0]["event"]["difference"]["observed"], "A != B")
        self.assertEqual(verify_ledger(ledger), (True, []))

    def test_duplicate_transition_id_is_rejected(self):
        ledger = []
        append_event(ledger, fact_event())
        with self.assertRaisesRegex(ValueError, "transition_id already exists"):
            append_event(ledger, fact_event())

    def test_broken_ledger_cannot_be_extended(self):
        ledger = []
        append_event(ledger, fact_event())
        ledger[0]["event"]["difference"]["observed"] = "tampered"
        with self.assertRaisesRegex(ValueError, "event_hash"):
            append_event(ledger, {**fact_event(), "transition_id": "T-002"})

if __name__ == "__main__":
    unittest.main(verbosity=2)
