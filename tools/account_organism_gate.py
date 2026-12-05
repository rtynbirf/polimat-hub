#!/usr/bin/env python3
"""Account-organism gate: compare live inventory, index SSOT and role matrix.

No mutation. UNKNOWN relations stay UNKNOWN. Exit 0 only when repository
membership agrees across the three supplied evidence sets.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any


def load_json(path: str) -> dict[str, Any]:
    with open(path, encoding="utf-8") as stream:
        value = json.load(stream)
    if not isinstance(value, dict):
        raise ValueError(f"{path}: root must be an object")
    return value


def matrix_names(path: str) -> list[str]:
    names: list[str] = []
    with open(path, encoding="utf-8") as stream:
        for line in stream:
            if not re.match(r"^\|\s*\d+\s*\|", line):
                continue
            cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
            if len(cells) < 2:
                continue
            name = cells[1].strip("`").strip()
            if name:
                names.append(name)
    return names


def duplicates(values: list[str]) -> list[str]:
    seen: set[str] = set()
    repeated: set[str] = set()
    for value in values:
        if value in seen:
            repeated.add(value)
        seen.add(value)
    return sorted(repeated)


def audit(inventory: dict[str, Any], index: dict[str, Any], matrix: list[str]) -> dict[str, Any]:
    repos = inventory.get("repos", [])
    projects = index.get("projects", [])
    if not isinstance(repos, list) or not isinstance(projects, list):
        raise ValueError("inventory.repos and index.projects must be arrays")

    live_names = [r["name"] for r in repos if isinstance(r, dict) and r.get("name")]
    archived_names = {
        r["name"] for r in repos
        if isinstance(r, dict) and r.get("name") and r.get("archived") is True
    }
    active_names = set(live_names) - archived_names
    index_names = [p["id"] for p in projects if isinstance(p, dict) and p.get("id")]
    matrix_set = set(matrix)
    index_set = set(index_names)
    live_set = set(live_names)
    index_by_id = {p["id"]: p for p in projects if isinstance(p, dict) and p.get("id")}

    findings = {
        "live_missing_from_index": sorted(active_names - index_set),
        "index_not_live_or_archived": sorted(index_set - active_names),
        "live_missing_from_matrix": sorted(live_set - matrix_set),
        "matrix_not_live": sorted(matrix_set - live_set),
        "duplicate_live_names": duplicates(live_names),
        "duplicate_index_ids": duplicates(index_names),
        "duplicate_matrix_names": duplicates(matrix),
        "index_entries_missing_ref": sorted(
            p.get("id", "<unknown>") for p in projects
            if isinstance(p, dict) and p.get("status") == "ACTIVE"
            and not p.get("ref")
        ),
        "index_entries_missing_description": sorted(
            p.get("id", "<unknown>") for p in projects
            if isinstance(p, dict) and p.get("status") == "ACTIVE"
            and not p.get("description")
        ),
        "index_ref_drift": sorted(
            name for name in active_names
            if name in index_by_id
            and next((r.get("head_sha") for r in repos if r.get("name") == name), None)
            and not next(r.get("head_sha") for r in repos if r.get("name") == name).startswith(str(index_by_id[name].get("ref", "")))
        ),
        "head_sha_unknown": sorted(
            r["name"] for r in repos
            if r.get("name") in active_names and not r.get("head_sha")
        ),
    }
    failures = sum(len(items) for key, items in findings.items() if key != "head_sha_unknown")
    unknowns = len(findings["head_sha_unknown"])
    verdict = "DRIFT" if failures else ("PASS_WITH_UNKNOWN" if unknowns else "PASS")
    return {
        "schema": "account-organism-audit/v1",
        "collected_at": inventory.get("collected_at"),
        "owner": index.get("owner"),
        "counts": {
            "live_total": len(live_names),
            "live_active": len(active_names),
            "live_archived": len(archived_names),
            "index_active": len(index_names),
            "matrix_total": len(matrix),
        },
        "findings": findings,
        "verdict": verdict,
        "failure_count": failures,
        "unknown_count": unknowns,
        "policy": {
            "destructive_actions": "never performed",
            "unknown_relations": "preserved as unknown; membership audit does not infer edges",
        },
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inventory", required=True, help="repo_inventory.py JSON output")
    parser.add_argument("--index", required=True, help="index/projects.json")
    parser.add_argument("--matrix", required=True, help="REPOSITORY-ROLE-MATRIX markdown")
    parser.add_argument("--json-out", help="optional report path")
    args = parser.parse_args(argv)

    report = audit(load_json(args.inventory), load_json(args.index), matrix_names(args.matrix))
    rendered = json.dumps(report, ensure_ascii=False, indent=2)
    print(rendered)
    if args.json_out:
        Path(args.json_out).write_text(rendered + "\n", encoding="utf-8")
    return 0 if report["verdict"] == "PASS" else (2 if report["verdict"] == "PASS_WITH_UNKNOWN" else 1)


if __name__ == "__main__":
    sys.exit(main())
