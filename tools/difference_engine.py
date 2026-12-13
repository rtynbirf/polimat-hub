#!/usr/bin/env python3
"""Reference contract validator for GENESIS · LFS Difference Engine.

This module validates transition shape and classifies reported membrane checks.
It is intentionally not a ledger, truth engine, signature verifier, or source of
truth. Nemoy owns witness genealogy; Lex Naturae owns claim/evidence validation;
Factum owns its own state/witness mechanisms.
"""
from __future__ import annotations

from typing import Any


CLOSURES = {"VERDICT_FACT", "VERDICT_DECISION", "QUESTION_REGISTERED"}
GATES = ("origin", "integrity", "evidence", "independence", "authority")


def _nonempty(value: Any) -> bool:
    if value is None:
        return False
    if isinstance(value, str):
        return bool(value.strip())
    if isinstance(value, (list, tuple, dict, set)):
        return bool(value)
    return True


def validate_transition(event: dict[str, Any]) -> list[str]:
    """Return exact field-level defects; empty means shape-valid, not true."""
    errors: list[str] = []
    required = (
        "transition_id", "schema_version", "actor", "scope", "difference",
        "inquiry", "verdict", "residue",
    )
    for field in required:
        if not _nonempty(event.get(field)):
            errors.append(f"{field}: required and non-empty")

    verdict = event.get("verdict")
    if verdict not in CLOSURES:
        errors.append("verdict: must be VERDICT_FACT, VERDICT_DECISION, or QUESTION_REGISTERED")
        return errors

    if not _nonempty(event.get("before_ref")):
        errors.append("before_ref: required; use an explicit UNKNOWN object when unavailable")

    residue = event.get("residue")
    if not isinstance(residue, (dict, list)) or not residue:
        errors.append("residue: closure must preserve a non-empty residue structure")

    if verdict == "VERDICT_FACT":
        if not _nonempty(event.get("evidence_refs")):
            errors.append("evidence_refs: fact closure requires evidence references")
        if not _nonempty(event.get("verification")):
            errors.append("verification: fact closure requires method and result")
    elif verdict == "VERDICT_DECISION":
        if not _nonempty(event.get("authority")):
            errors.append("authority: decision closure requires authority or explicit UNKNOWN")
        if not _nonempty(event.get("alternatives")):
            errors.append("alternatives: decision closure records considered alternatives")
        if not _nonempty(event.get("review_condition")):
            errors.append("review_condition: decision closure needs a reconsideration condition")
    elif verdict == "QUESTION_REGISTERED":
        question = event.get("next_question")
        if not isinstance(question, dict):
            errors.append("next_question: QUESTION_REGISTERED requires a structured question")
        else:
            for field in ("question_id", "text", "derived_from", "falsifier"):
                if not _nonempty(question.get(field)):
                    errors.append(f"next_question.{field}: required and non-empty")

    # Hashes, signatures, receipts, scores and model outputs are references/signals,
    # never substitutes for evidence or a semantic verdict.
    return errors


def membrane_verdict(checks: dict[str, bool | None]) -> tuple[str, list[str]]:
    """Classify reported gate results; this function does not perform the checks.

    True = reported pass, False = reported fail, missing/non-boolean = UNKNOWN.
    """
    failures = [name for name in GATES if checks.get(name) is False]
    unknowns = [name for name in GATES if checks.get(name) is not True and checks.get(name) is not False]
    if failures:
        return "REJECT_WITH_REASON", [f"{name}: failed" for name in failures]
    if unknowns:
        return "HOLD_FOR_EVIDENCE", [f"{name}: UNKNOWN" for name in unknowns]
    return "ACCEPT_WITH_SCOPE", []
