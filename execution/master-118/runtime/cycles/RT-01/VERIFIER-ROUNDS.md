# Independent verifier round ledger — RT-01 (auditor identity: agent-50f0f5fa)

The same independent auditor (isolated context, own clones in /tmp, read-only
access to the executor's dispatcher snapshot) re-verified RT-01 across 7 rounds.
Every FAIL verdict below was recorded in the dispatcher journal; every
remediation was re-audited. This ledger is the receipt for the final PASS.

| Round | Attempt | Verdict | Findings | Remediation |
|---|---|---|---|---|
| 1 | 1 | FAIL | 4 findings: false "claim token not revealed in PR"; claimed-snapshot mislabeled as submitted; missing submission.json reference; stale diff stat | report rewritten truthfully (attempt 2) |
| 2 | 4 | FAIL | N1 false token attribution to a sqlite blob; N2 report-vs-tree contradiction; N3 attempt numbering | blob moved to attempt1/, ledger created (attempt 5) |
| 3 | 5 | FAIL | N4 ledger row invented a "VERIFIED FAIL" event; N5 live token committed; N6 heartbeat observation | ledger rows separate report-verdict vs dispatcher-event; N5 process adopted (attempt 6) |
| 4 | 6 | FAIL | N7 attempt6/claim.json committed with live token + report denied it; N8/N9 observations | file removed from tree, violation disclosed, mirror publication process fixed (attempt 7) |
| 5 | 7 | FAIL | N10 disclosure undercounted pre-submit publications; N11/N12 observations | computed publication-timing table (git log --follow + journal) replaces all hand-written timing claims (attempt 8) |
| 6 | 8 | FAIL | N13 mirror-pending "ONLY" list omitted removed attempt6/claim.json; N14/N15 observations | pending list computed by tree presence (git cat-file -e) (attempt 9) |
| 7 | 9 | **PASS** | — | final: verified head a5742af7281b30f8639cf064d76e174de2ece191, patch digest a684ef0dfb2692a77ccdd92f55764f8f257da8ef9743c2e12f93d1c2a0f160f9, dispatcher tests 9/9, journal of 37 events authentic, zero factual contradictions |

## Final verdict quote (round 7)

"VERDICT: PASS — рекомендую диспетчеру зафиксировать verify(RT-01, PASS) и
закрыть RT-01 как DONE."

## What the auditor verified independently (round 7)

- patch digest recomputed, byte-identical to attempt2/patch.diff
- dispatcher contract tests rerun on the pinned head: 9/9 OK
- full dispatcher event journal (37 events) cross-checked against every claim
- all published claim tokens replay-tested: dead ("no live lease owned by this worker")
- systematic path sweep of REPORT: the 6 mirror-pending paths are exactly the
  absent ones; no other referenced path is missing
- negative gate tests: reopen from SUBMITTED rejected; self-verification rejected;
  independent PASS → DONE works on the auditor's own snapshot copy

## Mirror commit note

The mirror commit (this one) is recorded by the operator after the PASS verdict.
It publishes the mirror-pending evidence files (submission.json, the final
dispatcher-submitted.sqlite3 snapshot with all 37 events, attempt6/7/9
claim.json) and mirrors the dispatcher DONE transition into tasks.json.
It changes no source code; the verified patch is byte-identical (digest
a684ef0dfb2692a77ccdd92f55764f8f257da8ef9743c2e12f93d1c2a0f160f9).
