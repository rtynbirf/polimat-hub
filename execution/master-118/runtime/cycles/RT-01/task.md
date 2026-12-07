# Agent task
ID: RT-01
Base branch: main
Base SHA: 8972e84e45118bd5f12e6e33ddd3ab9ff19501d6

Bounded brief: complete one real dispatcher-backed worker evidence lifecycle on
task RT-01 (bootstrap integration task): claim with live lease, implement one
minimal real hardening of the evidence pipeline, submit evidence against the
claim token, hand the patch to an independent verifier, record the verdict in
the dispatcher snapshot.

Chosen bounded work: evidence schema gate in the dispatcher state machine.
Before: verify(PASS) accepted any stored evidence, so a task could reach DONE
without the exact verified commit or the verified patch digest — the exact
"worker cannot complete the cycle honestly" gap from the master #118 audit.
After: submit() format-checks base_sha/head_sha (40-hex), patch_sha256 (64-hex)
and test_results (non-empty list of strings); verify(PASS) requires the full
set. FAIL/BLOCKED verdicts stay unrestricted: an auditor may always reject.
Two new tests cover the gate.
