# Приёмка и закрытие #118

## Gates
- [ ] G0 live inventory, pagination, metadata, HEAD SHA; inaccessible repos listed.
- [ ] G1 audit record per repo; exceptions evidenced; UNKNOWN explicit.
- [ ] G2 priority contracts have type, owner, provider/consumer evidence and source SHA.
- [ ] G3 agent dispatch E2E; independent readback auditor; receipt and limitations.
- [ ] G4 Semantic Core source-to-result tests; provenance, consent, UNKNOWN preserved.
- [ ] G5 Singulyar E2E, responsive, accessibility, offline; production SHA verified; devices separately.
- [ ] G6 completion-law coverage: numerator/denominator/exclusions/path+SHA/PR/CI/verifier.
- [ ] G7 karta regenerated from canonical sources; reproducibility and stale gate tested.
- [ ] G8 independent red-team audit, residual risk register, evidence bundle, human sign-off.

## Mandatory evidence
For every PASS: repo+SHA, command/workflow, raw result/artifact, timestamp, verifier role. Production: release SHA and readback. Device: model/OS/browser/assistive technology, build SHA, operator, date, steps and result. Consent/security/visibility decisions: authorized approval record without secrets.

## Global close criteria
1. Every mandatory task DONE or explicitly human-approved non-blocking exception. BLOCKED/UNKNOWN cannot be silently waived.
2. P0/P1 findings resolved or have approved containment/exception.
3. No critical consumer regression.
4. No unreviewed protected-branch or destructive changes.
5. Independent auditor PASS on final bundle and exact release SHA.
6. Human owner explicitly confirms closure of master issue #118.

DONE means acceptance passed and evidence linked. PARTIAL means some checks passed but required checks remain. BLOCKED/UNKNOWN require reason and owner. This package is not completion of #118; it is READY FOR EXECUTION.