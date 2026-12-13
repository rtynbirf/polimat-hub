#!/usr/bin/env python3
"""Reference validator for GENESIS · LFS Difference Engine.

This module is deliberately a validator/projection, not a second source of truth.
It does not decide whether a claim is true, whether a question is meaningful,
or whether evidence is independent. Those judgments must arrive with provenance.
Only Python's standard library is used.
"""
from __future__ import annotations

from hashlib import sha256
import json
from typing import Any, Iterable


CLOSURES = {"VERDICT_FACT", "VERDICT_DECISION", "QUESTION_REGISTERED"}
def canonical_bytes(value: Any) -> bytes:
    """Stable JSON encoding for integrity checks; not a signature or truth proof."""
    return json.dumps(
        value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False
    ).encode("utf-8")


def content_hash(value: Any) -> str:
    return sha256(canonical_bytes(value)).hexdigest()


def _nonempty(value: Any) -> bool:
    if value is None:
        return False
    if isinstance(value, str):
        return bool(value.strip())
    if isinstance(value, (list, tuple, dict, set)):
        return bool(value)
    return True


def validate_transition(event: dict[str, Any]) -> list[str]:
    """Return exact field-level defects; an empty list means schema-shape valid only."""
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
    """Classify supplied checks without pretending to perform them.

    True = reported pass, False = reported fail, None/missing = unknown.
    """
    required = ("origin", "integrity", "evidence", "independence", "authority")
    failures = [name for name in required if checks.get(name) is False]
    unknowns = [name for name in required if checks.get(name) is not True and checks.get(name) is not False]
    if failures:
        return "REJECT_WITH_REASON", [f"{name}: failed" for name in failures]
    if unknowns:
        return "HOLD_FOR_EVIDENCE", [f"{name}: UNKNOWN" for name in unknowns]
    return "ACCEPT_WITH_SCOPE", []


def append_event(ledger: list[dict[str, Any]], event: dict[str, Any]) -> dict[str, Any]:
    """Append a hash-linked event. Existing entries are never rewritten."""
    valid, chain_errors = verify_ledger(ledger)
    if not valid:
        raise ValueError("; ".join(chain_errors))
    errors = validate_transition(event)
    if errors:
        raise ValueError("; ".join(errors))
    transition_id = event["transition_id"]
    if any(item.get("event", {}).get("transition_id") == transition_id for item in ledger):
        raise ValueError(f"transition_id already exists: {transition_id}")
    # Snapshot through canonical JSON so caller-side mutation cannot rewrite history.
    snapshot = json.loads(canonical_bytes(event).decode("utf-8"))
    previous = ledger[-1]["event_hash"] if ledger else "GENESIS"
    envelope = {"previous_hash": previous, "event": snapshot}
    entry = {**envelope, "event_hash": content_hash(envelope)}
    ledger.append(entry)
    return entry


def verify_ledger(ledger: Iterable[dict[str, Any]]) -> tuple[bool, list[str]]:
    """Verify chain linkage and bytes; says nothing about truth or signer identity."""
    previous = "GENESIS"
    errors: list[str] = []
    for index, entry in enumerate(ledger):
        if entry.get("previous_hash") != previous:
            errors.append(f"entry[{index}].previous_hash: chain break")
        envelope = {"previous_hash": entry.get("previous_hash"), "event": entry.get("event")}
        expected = content_hash(envelope)
        if entry.get("event_hash") != expected:
            errors.append(f"entry[{index}].event_hash: content mismatch")
        previous = entry.get("event_hash", "")
    return not errors, errors


def project_latest(ledger: Iterable[dict[str, Any]]) -> dict[str, dict[str, Any]]:
    """Build a disposable projection; the append-only ledger remains authoritative."""
    latest: dict[str, dict[str, Any]] = {}
    for entry in ledger:
        event = entry["event"]
        latest[event["transition_id"]] = event
    return latest
