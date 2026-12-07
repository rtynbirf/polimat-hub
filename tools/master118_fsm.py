#!/usr/bin/env python3
"""Read-only scheduler and validator for master issue #118 tasks.

This tool never dispatches remote agents and never mutates task state. It computes
which READY tasks are dependency-clear and safe to claim in an external executor.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_MANIFEST = ROOT / "execution" / "master-118" / "tasks.json"
STATES = {
    "NEW", "DISCOVERED", "READY", "CLAIMED", "EXECUTING", "SUBMITTED",
    "VERIFYING", "DONE", "BLOCKED", "AWAITING_HUMAN", "FAILED",
    "CANCELLED", "SUPERSEDED",
}


def load_manifest(path: Path) -> dict:
    with path.open(encoding="utf-8") as stream:
        data = json.load(stream)
    if not isinstance(data, dict) or not isinstance(data.get("tasks"), list):
        raise ValueError("manifest must be an object with a tasks array")
    return data


def validate(manifest: dict) -> list[str]:
    errors: list[str] = []
    tasks = manifest["tasks"]
    by_id: dict[str, dict] = {}
    for task in tasks:
        if not isinstance(task, dict):
            errors.append("task entry must be an object")
            continue
        task_id = task.get("id")
        if not isinstance(task_id, str) or not task_id:
            errors.append("task has missing/invalid id")
            continue
        if task_id in by_id:
            errors.append(f"duplicate task id: {task_id}")
        by_id[task_id] = task
        if task.get("status") not in STATES:
            errors.append(f"{task_id}: invalid state {task.get('status')!r}")
        if not task.get("repo") or not task.get("title"):
            errors.append(f"{task_id}: repo and title are required")
        if not isinstance(task.get("depends_on", []), list):
            errors.append(f"{task_id}: depends_on must be an array")
        if not isinstance(task.get("human_gate"), bool):
            errors.append(f"{task_id}: human_gate must be boolean")

    for task_id, task in by_id.items():
        for dep in task.get("depends_on", []):
            if dep not in by_id:
                errors.append(f"{task_id}: unknown dependency {dep}")

    # Detect dependency cycles with a depth-first traversal.
    visiting: set[str] = set()
    visited: set[str] = set()

    def visit(task_id: str) -> None:
        if task_id in visiting:
            errors.append(f"dependency cycle detected at {task_id}")
            return
        if task_id in visited:
            return
        visiting.add(task_id)
        for dep in by_id[task_id].get("depends_on", []):
            if dep in by_id:
                visit(dep)
        visiting.remove(task_id)
        visited.add(task_id)

    for task_id in by_id:
        visit(task_id)
    return errors


def snapshot(manifest: dict) -> dict:
    by_id = {task["id"]: task for task in manifest["tasks"]}
    eligible = []
    waiting = []
    for task in manifest["tasks"]:
        if task.get("status") != "READY":
            continue
        pending = [dep for dep in task.get("depends_on", [])
                   if dep not in by_id or by_id[dep].get("status") != "DONE"]
        if pending:
            waiting.append({"id": task["id"], "waiting_for": pending})
        elif task.get("human_gate"):
            waiting.append({"id": task["id"], "waiting_for": ["HUMAN_APPROVAL"]})
        else:
            eligible.append(task["id"])
    counts = {}
    for task in manifest["tasks"]:
        state = task.get("status", "INVALID")
        counts[state] = counts.get(state, 0) + 1
    return {
        "master_issue": manifest.get("master_issue"),
        "initiative_status": manifest.get("initiative_status", "UNKNOWN"),
        "task_count": len(manifest["tasks"]),
        "state_counts": counts,
        "eligible_to_claim": eligible,
        "waiting": waiting,
        "dispatch_mode": "READ_ONLY_NO_REMOTE_AGENT_DISPATCH",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    parser.add_argument("--json", action="store_true", help="print machine-readable snapshot")
    args = parser.parse_args()
    try:
        manifest = load_manifest(args.manifest)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    errors = validate(manifest)
    if args.json:
        result = snapshot(manifest)
        result["validation_errors"] = errors
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        if errors:
            print("INVALID")
            for error in errors:
                print(f"- {error}")
        else:
            result = snapshot(manifest)
            print(f"VALID: {result['task_count']} tasks")
            print("Eligible to claim: " + (", ".join(result["eligible_to_claim"]) or "none"))
            for item in result["waiting"]:
                print(f"Waiting: {item['id']} <- {', '.join(item['waiting_for'])}")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
