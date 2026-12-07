# agent(RT-01): evidence schema gate — implementation proposal

- Task: RT-01 (bootstrap: prove dispatcher-backed worker evidence lifecycle)
- Executor: agent-worker:sandbox-z-20261207 (dispatcher claim, live lease, attempt 1)
- Base SHA: 8972e84e45118bd5f12e6e33ddd3ab9ff19501d6 (main)
- Patch SHA256: c832c41eeb7aef21e5fc4289f6ac55405e9d48668f17e0fd78ce909acad193c6
- Diff: dispatcher.py +43/-8, test_dispatcher.py +29/-8 (evidence schema gate + 2 tests)
- Tests: 7/7 dispatcher contract tests OK (was 5/5), smoke OK, FSM 6/6 OK, organism gate 7/7 OK
  (exact commands and results: cycles/RT-01/test-results.txt)
- Claim token: held by dispatcher, not revealed in the PR
- State after submit: SUBMITTED (snapshot: cycles/RT-01/dispatcher-claimed.sqlite3)
- Protected paths touched: none
- Independent verification: pending — pinned to the PR head SHA recorded in submission.json

Honest notes:
- The earlier suspicion of a broken push filter in master118-runtime.yml
  was a display-pipeline artifact and is RETRACTED: the file contains
  branches: [main] and parses as ["main"] (verified by byte ordinals).
- The hosted Copilot worker path needs the COPILOT_GITHUB_TOKEN secret,
  which is not configured; this cycle runs the same dispatcher protocol
  with a sandbox executor, so the lifecycle itself is exercised end to end.
