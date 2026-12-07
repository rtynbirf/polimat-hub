# Master #118 runtime MVP

A local-first task coordinator. It implements durable SQLite state, exclusive time-bounded leases,
dependency gating, lease renewal/recovery, evidence-gated submission, and a distinct verifier.
It **does not execute agent code**, dispatch remote workers, provision credentials, or make a
PASS verdict truthful by itself. A human or independently governed auditor must inspect evidence.

Python 3.10+, standard library only.

```sh
python3 -m unittest discover -s execution/master-118/runtime -p 'test_*.py' -v
python3 execution/master-118/runtime/dispatcher.py status
python3 execution/master-118/runtime/dispatcher.py claim --worker local-agent-01 --lease 300
# Pass the returned claim_token to heartbeat and submit; treat it as a secret.
```

Submission evidence JSON must contain `base_sha` and `test_results`. Verification requires
a different actor from the executor. Heartbeat and submit require the opaque claim token; the token is cleared on submit or lease expiry. Runtime state defaults to `.state/master118.sqlite3`;
do not commit that local state file. Use one process/SQLite database per coordination domain.
