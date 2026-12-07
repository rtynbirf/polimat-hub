# agent(RT-01): evidence schema gate + reopen — final report

- Task: RT-01 (bootstrap: prove dispatcher-backed worker evidence lifecycle)
- Executor: agent-worker:sandbox-z-20261207 (dispatcher claims with live leases)
- Base SHA: 8972e84e45118bd5f12e6e33ddd3ab9ff19501d6 (main)
- Patch (source-only vs base): dispatcher.py +64/-4, test_dispatcher.py +46/-4,
  digest a684ef0dfb2692a77ccdd92f55764f8f257da8ef9743c2e12f93d1c2a0f160f9

## Attempt ledger (terminology: dispatcher claims vs content attempts)

The dispatcher counts claims; the patch had two content versions. Mapping:

| dispatcher claim | content | head | outcome | actor |
|---|---|---|---|---|
| attempt 1 | patch v1 (gate only) | 2b50b371dd35a9809d91be7d1c135415c3ab5410 | VERIFIED FAIL — report honesty (4 findings) | independent-verifier:agent-50f0f5fa |
| attempt 2 | patch v2 (gate + reopen) | 95d80d93eb2a718d07f2379ae441d94e66fc5144 | withdrawn BLOCKED — head orphaned by pentad tick 57296ed after submit | operator:sandbox-z-20261207 |
| attempt 3 | (no new content) | 95d80d93eb2a718d07f2379ae441d94e66fc5144 | withdrawn BLOCKED — operator error: stale submission.json used after script assertion crash | operator:sandbox-z-20261207 |
| attempt 4 | patch v2 (rebase of patch v2 onto tick) | a20c1f15f8215f2b66ba2340303377114d36def9 | round-2 audit report verdict: FAIL (N1-N3) by independent-verifier:agent-50f0f5fa; dispatcher event: withdrawn BLOCKED by operator:sandbox-z-20261207 for remediation — no VERIFIED FAIL event exists for attempt 4 | independent-verifier:agent-50f0f5fa (report) + operator:sandbox-z-20261207 (withdrawal) |
| attempt 5 | (no new source) | bfb42e7841556540ba812e20ef55195dde19fff0 | round-3 audit report verdict: FAIL (N4) by independent-verifier:agent-50f0f5fa; dispatcher event: withdrawn BLOCKED by operator:sandbox-z-20261207 for N4 remediation — no VERIFIED FAIL event exists for attempt 5 | independent-verifier:agent-50f0f5fa (report) + operator:sandbox-z-20261207 (withdrawal) |
| attempt 6 | (no new source) | df8f95457b9fe2ac09c8695dd4b126469107f58e | round-4 audit report verdict: FAIL (N7) by independent-verifier:agent-50f0f5fa; dispatcher event: withdrawn BLOCKED by operator:sandbox-z-20261207 for N7 remediation — no VERIFIED FAIL event exists for attempt 6 | independent-verifier:agent-50f0f5fa (report) + operator:sandbox-z-20261207 (withdrawal) |
| attempt 7 | (no new source) | 1ad98196a458a0287e4ad22820011e4dc6b523a5 | round-5 audit report verdict: FAIL (N10) by independent-verifier:agent-50f0f5fa; dispatcher event: withdrawn BLOCKED by operator:sandbox-z-20261207 for N10 remediation — no VERIFIED FAIL event exists for attempt 7 | independent-verifier:agent-50f0f5fa (report) + operator:sandbox-z-20261207 (withdrawal) |
| attempt 8 | (no new source) | a430789546febf2a1819326a0aa5a966cadce528 | round-6 audit report verdict: FAIL (N13) by independent-verifier:agent-50f0f5fa; dispatcher event: withdrawn BLOCKED by operator:sandbox-z-20261207 for N13 remediation — no VERIFIED FAIL event exists for attempt 8 | independent-verifier:agent-50f0f5fa (report) + operator:sandbox-z-20261207 (withdrawal) |
| attempt 9 (this submission) | (no new source) | recorded in submission.json after commit | pending independent verification | — |

Every transition above is an event in the dispatcher journal (claim.json, sqlite
snapshots and the event log together reproduce the full chain).

## What the patch does (cumulative, content v2)
1. Evidence schema gate: dispatcher.submit() format-checks base_sha/head_sha
   (40-hex), patch_sha256 (64-hex), test_results (non-empty list of strings);
   dispatcher.verify(PASS) requires the full set before DONE; FAIL/BLOCKED
   stay unrestricted — an auditor may always reject.
2. reopen transition (retry gap closed by the cycle itself): a FAILED or
   BLOCKED task returns to READY with attempt count preserved; forbidden from
   live states (CLAIMED/SUBMITTED) and terminal states (DONE/CANCELLED/SUPERSEDED).
   History is not lost: reopen keeps the event journal, and each submit wrote
   its full evidence into the SUBMITTED event payload.

## Test results (fresh runs at evidence build time)
- dispatcher contract tests: Ran 9 tests, OK (exit=0)
- smoke: Ran 3 tests, OK (exit=0)
- master118 fsm: Ran 6 tests, OK (exit=0)
- account organism gate: Ran 7 tests, OK (exit=0)
- manifest snapshot: VALID: 25 tasks (exit=0)
Exact commands and summaries: attempt2/test-results.txt

## Verification round 2 findings (independent auditor, agent-50f0f5fa) — remediated here
1. REPORT.md falsely attributed attempt-2 claim token to the committed
   dispatcher-submitted.sqlite3 — in fact that blob was the attempt-1 submitted
   snapshot (attempt-1 token, SUBMITTED head 2b50b371). Remediation: the blob is
   moved to attempt1/dispatcher-submitted.sqlite3 where it belongs and is
   referenced truthfully; claim tokens live in attempt*/claim.json (all committed
   with this change, reconstructed from the dispatcher journal where one was
   missing) and in the dispatcher journal itself; a fresh submitted snapshot is
   added by the mirror commit after verification.
2. REPORT.md contradicted the tree by describing dispatcher-submitted.sqlite3 as
   a future mirror-commit file while a stale copy was already committed.
   Remediation: same as above — moved to attempt1/, mirror-commit references now
   name only submission.json and dispatcher-submitted.sqlite3 at the cycle root.
3. "2 attempts" header conflicted with the dispatcher's 4 claims. Remediation:
   the attempt ledger table above states both countings explicitly.

## Verification round 5 findings (independent auditor, agent-50f0f5fa) — remediated here
1. N10 (blocking): the disclosure paragraph claimed claim.json files were committed
   "after that lease was already dead" with "one documented exception" (attempt 5).
   Measured history contradicts this: attempt 1 was also committed pre-submit
   (8 seconds before), and attempts 2-3 were committed while the nominal lease
   windows had not expired. Remediation: the computed publication-timing table
   below replaces all hand-written timing claims; it is derived from git history
   and the dispatcher journal at report build time.
2. N11 (observation): the attempt-6 token remains reachable in git history via
   the df8f954 blob; REPORT disclosed this, and the mirror commit adds only the
   canonical attempt6/claim.json copy. The attempt-7 token was never committed
   pre-submit — the N5/N7 process held for attempts 7 and up.
3. N12 (observation): no HEARTBEAT for attempts 3-7 (long leases); no claims made.

## Claim token publication timing (computed from git history + dispatcher journal)

| attempt | claim.json added in commit | commit time (UTC) | claim time | submit time | state at commit |
|---|---|---|---|---|---|
| attempt 1 | 2b50b37 | 15:13:52 | 15:07:42 | 15:14:00 | token LIVE at commit (pre-submit publication) |
| attempt 2 | a20c1f1 | 15:26:12 | 15:23:59 | 15:25:04 | token nullified by submit at commit time |
| attempt 3 | 6923ac1 | 15:39:25 | 15:28:01 | 15:28:19 | token nullified by submit at commit time |
| attempt 4 | 6923ac1 | 15:39:25 | 15:28:49 | 15:29:05 | token nullified by submit at commit time |
| attempt 5 | 6923ac1 | 15:39:25 | 15:38:49 | 15:44:13 | token LIVE at commit (pre-submit publication) |
| attempt 6 | df8f954 | 15:52:31 | 15:52:30 | 15:54:26 | token LIVE at commit (pre-submit publication); removed in 1ad9819 |
| attempt 7 | (never committed; mirror-commit-pending) | — | 15:59:37 | 16:01:42 | n/a |
| attempt 8 | (never committed; mirror-commit-pending) | — | 16:08:45 | 16:15:33 | n/a |
| attempt 9 | (never committed; mirror-commit-pending) | — | 16:21:33 | (pending — this submission) | n/a |

## Claim token disclosure (truthful statement)
Claim tokens are ephemeral credentials of the dispatcher state machine, valid only
while a lease is live. The timing table above is the authoritative publication
history, computed at build time: pre-submit (token-live) publications of claim.json:
attempt 1, attempt 5, attempt 6; post-nullification commits: attempt 2, attempt 3, attempt 4; never committed
before submit: attempt 7, attempt 8, attempt 9 (published by the mirror commit only, per the
N5/N7 process). All tokens published so far are dead (auditor-verified replay
rejection: "no live lease owned by this worker"). The dispatcher journal shows no
submit of this task other than the executor's own attempts.

## Evidence files (actual paths in this PR)
- attempt1/: claim.json, patch.diff, patch.sha256, diff-stat.txt,
  dispatcher-claimed.sqlite3, dispatcher-submitted.sqlite3, test-results.txt
  (attempt-1 submitted snapshot: attempt-1 token, SUBMITTED head 2b50b371)
- attempt2/: claim.json, patch.diff, patch.sha256, diff-stat.txt, test-results.txt,
  dispatcher-submitted.sqlite3 (journal snapshot through attempt 2: it ends with
  the attempt-2 SUBMITTED event referencing head 95d80d93, which was later
  orphaned by the rebase; kept as historical evidence of the withdrawal story,
  NOT the current submission)
- attempt3/: claim.json (withdrawn submission; no content change)
- attempt4/: claim.json (withdrawn submission; no content change)
- attempt5/: claim.json (withdrawn submission; no content change)
- mirror-commit-pending files (the ONLY tree paths referenced by this REPORT that
  do not exist in the verified head): submission.json (cycle root), dispatcher-submitted.sqlite3 (cycle root), attempt6/claim.json, attempt7/claim.json, attempt8/claim.json, attempt9/claim.json
  (removed from tree / never committed, per the N5/N7 process: published only
  after submit)
- REPORT.md (this file)

## Verification round 3 findings (independent auditor, agent-50f0f5fa) — remediated here
1. N4 (blocking): the attempt-ledger row for attempt 4 claimed "VERIFIED FAIL" by
   the auditor — but the dispatcher journal holds "VERIFIED BLOCKED" by the
   operator (voluntary withdrawal for remediation); the auditor's report verdict
   and the dispatcher event are different things. Remediation: ledger rows now
   state both explicitly, and rows 4-5 carry no VERIFIED FAIL attribution.
2. N5 (practice weakness, adopted): the attempt-5 claim token was committed to
   attempt5/claim.json while its lease was still live (dead now, auditor-verified
   replay rejection). Process change adopted for future cycles: claim.json is
   committed only after submit. For this cycle the token is dead at merge time.
3. N6 (observation): no HEARTBEAT event for attempt 5 (1800s lease made it
   unnecessary); this REPORT makes no claim about a heartbeat for attempt 5.

## Verification round 4 findings (independent auditor, agent-50f0f5fa) — remediated here
1. N7 (blocking, remediated by removal): commit df8f954 committed
   attempt6/claim.json with the attempt-6 token while its lease was still live
   (claim 15:52:30, commit 15:52:31, submit 15:54:26 — ~2 minutes of public
   live-token exposure), while this REPORT simultaneously claimed the file was
   mirror-commit-pending. The declared N5 process was violated by the same
   commit that declared it, and the report denied the violation. Remediation:
   attempt6/claim.json is REMOVED from the tree in this commit; it is published
   by the mirror commit after submit/verification, exactly as the round-3
   process declaration promised. The token is dead since submit (auditor-verified
   replay rejection); the dispatcher journal shows no submit of this task other
   than the executor's own attempts.
2. N8/N9 (observations): the executor's briefing repeated the false mirror-pending
   claim (N8) — this REPORT supersedes the briefing; the live-token exposure
   window was ~2 minutes with no exploitation evidence in the journal (N9).

## Snapshot integrity note
All committed sqlite snapshots are checkpointed into self-contained files
(WAL sidecars removed; each verified readable standalone in a clean directory:
attempt1/claimed = 2 events, attempt1/submitted = 3 events,
attempt2/submitted = 7 events). The journal-mode of snapshots is switched to
DELETE so no -wal/-shm sidecar is required to read them.

## Honest residuals
- Hosted Copilot worker path requires COPILOT_GITHUB_TOKEN repository secret,
  which is not configured; this cycle exercised the identical dispatcher protocol
  with a sandbox executor.
- The earlier suspicion of a broken push filter in master118-runtime.yml was a
  display-pipeline artifact and is retracted: the file contains branches: [main]
  and parses as ["main"] (verified by byte ordinals 0x5b 0x6d 0x61 0x69 0x6e 0x5d).
