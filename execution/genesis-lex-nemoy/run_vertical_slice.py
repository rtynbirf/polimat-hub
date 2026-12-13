#!/usr/bin/env python3
"""Real pinned-source vertical slice: GENESIS -> Lex Naturae -> Nemoy -> independent recovery.

This is an integration experiment, not a truth oracle. It runs the actual upstream
implementations checked out by the workflow at immutable commit SHAs.
"""
from __future__ import annotations
import argparse, hashlib, importlib.util, json, os, subprocess, sys
from pathlib import Path

WORKDIR = Path(__file__).resolve().parent
ROOT = WORKDIR.parents[1]
OUT = WORKDIR / "artifacts"
OUT.mkdir(parents=True, exist_ok=True)

def load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {name}: {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module

def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()

def verify_recovery():
    nemoy = load("branch_reconciliation_recovery", WORKDIR / "upstream/nemoy-svidetel/branch_reconciliation.py")
    dossier_path = OUT / "nemoy-dossier.json"
    expected = json.loads((OUT / "expected.json").read_text())
    dossier = json.loads(dossier_path.read_text())
    checker = nemoy.IndependentChecker()
    result = checker.verify_dossier(dossier)
    recovered_sha = sha(dossier_path)
    ok = (
        result.get("valid") is True
        and result.get("hash_ok_all_statements") is True
        and result.get("receipts_present") is True
        and result.get("findings_count", 0) > 0
        and recovered_sha == expected["dossier_sha256"]
    )
    report = {
        "schema": "GENESIS-LEX-NEMOY-RECOVERY-0.1",
        "dossier_sha256_expected": expected["dossier_sha256"],
        "dossier_sha256_recovered": recovered_sha,
        "independent_checker": result,
        "recovered": ok,
    }
    (OUT / "recovery-report.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))
    return 0 if ok else 3

def run():
    genesis = load("genesis_engine_v02", WORKDIR / "upstream/genesis-v05/engine_v0_2.py")
    lex = load("lex_naturae_integration", WORKDIR / "upstream/lex-naturae/lex_naturae.py")
    nemoy = load("branch_reconciliation_integration", WORKDIR / "upstream/nemoy-svidetel/branch_reconciliation.py")

    # 1. GENESIS: execute a real operator on a controlled input and verify its own event chain.
    rule = genesis.Rule("set", "integration_marker", {"meaning": "difference-preserved", "case": "vertical-slice-001"})
    compiler = genesis.GenesisCompiler(initial_rules=(rule,))
    before = json.loads(genesis.canonical(compiler.state))
    after = compiler.apply({"source": "integration:vertical-slice-001"})
    if not compiler.verify_ledger():
        raise RuntimeError("GENESIS event ledger verification failed")
    transformation = {
        "schema": "GENESIS-TRANSFORMATION-0.1",
        "upstream": {"repository": "rtynbirf/genesis-v05", "commit": os.environ["GENESIS_SHA"]},
        "operator_version": compiler.operator.version,
        "operator_sha256": compiler.operator.operator_hash,
        "before": before,
        "after": after,
        "event_count": len(compiler.events),
        "event_chain_valid": compiler.verify_ledger(),
        "final_event_sha256": compiler.events[-1].event_hash,
    }
    transform_path = OUT / "genesis-transformation.json"
    transform_path.write_text(json.dumps(transformation, ensure_ascii=False, sort_keys=True, indent=2) + "\n")
    transform_sha = sha(transform_path)

    # 2. Lex Naturae: validate a claim against the actual transformation bytes.
    claim = {
        "claim_id": "GENESIS-TRANSFORM-001",
        "statement": "The pinned GENESIS operator emitted the recorded transformation artifact and its local event chain verifies.",
        "kind": "observation",
        "scope": "controlled integration run vertical-slice-001",
        "scope_id": "genesis-lex-nemoy:vertical-slice-001",
        "status": "UNKNOWN",
        "testable_question": "Can an independent rerun with the same pinned source and input reproduce the transformation digest?",
        "evidence": [{
            "description": "Raw GENESIS transformation output from this run",
            "method": "direct_observation",
            "result": "Artifact bytes and SHA-256 are checked locally; semantic correctness is not asserted.",
            "protocol": "GENESIS-TRANSFORMATION-0.1",
            "raw_data_ref": "genesis-transformation.json",
            "raw_data_sha256": transform_sha,
        }],
    }
    claim_path = OUT / "lex-claim.json"
    claim_path.write_text(json.dumps(claim, ensure_ascii=False, indent=2) + "\n")
    claims = lex.load_claim_collection(claim_path.read_text(), base_dir=OUT)
    assessments = [c.assessment(base_dir=OUT) for c in claims]
    graph = lex.analyze_graph(claims, base_dir=OUT)
    lex_result = {
        "schema": "LEX-NATURAE-RESULT-0.1",
        "upstream": {"repository": "rtynbirf/lex-naturae", "commit": os.environ["LEX_SHA"]},
        "claim_sha256": sha(claim_path),
        "artifact_sha256": transform_sha,
        "assessments": assessments,
        "graph": graph,
        "valid": all(x.get("valid") is True for x in assessments) and not graph["errors"],
        "epistemic_status": "UNKNOWN",
        "limitation": "Structural and local artifact checks only; no semantic truth or source authenticity is inferred.",
    }
    lex_path = OUT / "lex-result.json"
    lex_path.write_text(json.dumps(lex_result, ensure_ascii=False, indent=2) + "\n")
    if not lex_result["valid"]:
        raise RuntimeError("Lex Naturae rejected the integration claim: " + json.dumps(lex_result, ensure_ascii=False))

    # 3. Nemoy: derive a continuation finding from two branches carrying exact upstream evidence refs.
    provenance = (
        f"genesis:sha256:{transform_sha}",
        f"lex-result:sha256:{sha(lex_path)}",
        f"lex-claim:sha256:{sha(claim_path)}",
    )
    branches = [
        nemoy.Branch(branch_id="genesis-source", context_id="vertical-slice-001",
                     origin="GENESIS pinned transformation", elements=(("artifact", transform_sha),),
                     provenance=provenance),
        nemoy.Branch(branch_id="lex-verified", context_id="vertical-slice-001",
                     origin="Lex Naturae local artifact assessment", parent_ids=("genesis-source",),
                     elements=(("artifact", transform_sha), ("lex_valid", "true")),
                     provenance=provenance),
    ]
    engine = nemoy.DGFNCGEngine(seed=42)
    findings = engine.reconcile(branches)
    if not findings:
        raise RuntimeError("Nemoy produced no finding for explicit parent continuation")
    dossier = engine.export_reproducibility_dossier(branches)
    dossier_path = OUT / "nemoy-dossier.json"
    dossier_path.write_text(json.dumps(dossier, ensure_ascii=False, sort_keys=True, indent=2) + "\n")
    checker = nemoy.IndependentChecker()
    statement_checks = [checker.verify_statement(s["bundle"], original_branches=branches)
                        for s in dossier["statements"]]
    roundtrip = checker.verify_dossier(dossier)
    nemoy_result = {
        "schema": "NEMOY-FINDING-RESULT-0.1",
        "upstream": {"repository": "rtynbirf/nemoy-svidetel", "commit": os.environ["NEMOY_SHA"]},
        "finding_count": len(findings),
        "findings": [{"finding_id": f.finding_id, "result_type": f.result_type.value,
                      "all_mandatory_passed": f.all_mandatory_passed(),
                      "gates": [{"name": g.name, "status": g.status.value} for g in f.gates]}
                     for f in findings],
        "statement_checks": statement_checks,
        "dossier_roundtrip": roundtrip,
        "dossier_sha256": sha(dossier_path),
    }
    (OUT / "nemoy-result.json").write_text(json.dumps(nemoy_result, ensure_ascii=False, indent=2) + "\n")
    expected = {"dossier_sha256": sha(dossier_path)}
    (OUT / "expected.json").write_text(json.dumps(expected, indent=2) + "\n")

    # Require structural and independent hash checks; finding gate verdicts remain as Nemoy reports them.
    if not roundtrip.get("valid") or not roundtrip.get("hash_ok_all_statements") or not roundtrip.get("receipts_present"):
        raise RuntimeError("Nemoy dossier failed independent round-trip verification")
    if not all(x.get("hash_ok") and x.get("independent_pass") for x in statement_checks):
        raise RuntimeError("Nemoy IndependentChecker did not independently verify every statement")

    # 4. Recovery occurs in a fresh Python process using only the exported dossier and its digest.
    cmd = [sys.executable, str(Path(__file__).resolve()), "--verify-recovery"]
    completed = subprocess.run(cmd, check=False, capture_output=True, text=True)
    (OUT / "recovery-subprocess.stdout").write_text(completed.stdout)
    (OUT / "recovery-subprocess.stderr").write_text(completed.stderr)
    if completed.returncode:
        raise RuntimeError(f"fresh-process recovery failed ({completed.returncode}): {completed.stderr}\n{completed.stdout}")

    manifest = {
        "schema": "GENESIS-LEX-NEMOY-TRACE-0.1",
        "upstream": {"genesis": os.environ["GENESIS_SHA"], "lex_naturae": os.environ["LEX_SHA"], "nemoy": os.environ["NEMOY_SHA"]},
        "artifacts": {p.name: sha(p) for p in sorted(OUT.iterdir()) if p.is_file()},
        "epistemic_boundary": "Lex status remains UNKNOWN; successful byte/schema checks do not prove semantic truth.",
    }
    (OUT / "trace-manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"trace": "COMPLETED", "genesis_sha256": transform_sha,
                      "lex_valid": lex_result["valid"], "lex_status": "UNKNOWN",
                      "nemoy_findings": len(findings), "fresh_process_recovery": "VERIFIED",
                      "manifest": str(OUT / "trace-manifest.json")}, ensure_ascii=False, indent=2))
    return 0

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--verify-recovery", action="store_true")
    args = parser.parse_args()
    raise SystemExit(verify_recovery() if args.verify_recovery else run())
