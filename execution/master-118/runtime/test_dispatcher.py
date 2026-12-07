import json, tempfile, time, unittest
from pathlib import Path
from dispatcher import Dispatcher, RuntimeErrorBase

FULL_EVIDENCE = {
 "base_sha": "a" * 40,
 "head_sha": "b" * 40,
 "test_results": ["unit:pass"],
 "patch_sha256": "c" * 64,
}

class RuntimeTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory(); self.root=Path(self.tmp.name)
  self.tasks=self.root/"tasks.json"; self.db=self.root/"state.sqlite"
  self.tasks.write_text(json.dumps({"tasks":[
   {"id":"A","title":"first","status":"READY","depends_on":[]},
   {"id":"B","title":"second","status":"READY","depends_on":["A"]}
  ]}))
  self.d=Dispatcher(self.db,self.tasks)
 def tearDown(self): self.tmp.cleanup()
 def test_claim_is_exclusive_and_dependency_gated(self):
  a=self.d.claim("agent-a",30); self.assertEqual(a["task_id"],"A")
  self.assertIsNone(self.d.claim("agent-b",30))
  with self.assertRaises(RuntimeErrorBase): self.d.submit("A","agent-b","wrong",dict(FULL_EVIDENCE))
 def test_claim_specific_task_and_dependency_gate(self):
  self.assertIsNone(self.d.claim("agent-a",30,"B"))
  claim=self.d.claim("agent-a",30,"A")
  self.assertEqual(claim["task_id"],"A")
  self.d.submit("A","agent-a",claim["claim_token"],dict(FULL_EVIDENCE))
  self.d.verify("A","auditor","PASS","verified")
  next_claim=self.d.claim("agent-b",30,"B")
  self.assertEqual(next_claim["task_id"],"B")

 def test_submit_requires_evidence_and_independent_verification(self):
  claim=self.d.claim("agent-a",30)
  with self.assertRaises(RuntimeErrorBase): self.d.submit("A","agent-a","wrong",dict(FULL_EVIDENCE))
  with self.assertRaises(RuntimeErrorBase): self.d.submit("A","agent-a",claim["claim_token"],{})
  self.d.submit("A","agent-a",claim["claim_token"],dict(FULL_EVIDENCE))
  with self.assertRaises(RuntimeErrorBase): self.d.verify("A","agent-a","PASS","")
  self.assertEqual(self.d.verify("A","auditor","PASS","checked")["status"],"DONE")
  self.assertEqual(self.d.claim("agent-b",30)["task_id"],"B")
 def test_verify_pass_requires_complete_evidence(self):
  claim=self.d.claim("agent-a",30)
  partial={"base_sha":"a"*40,"test_results":["unit:pass"]}
  self.d.submit("A","agent-a",claim["claim_token"],partial)
  with self.assertRaises(RuntimeErrorBase): self.d.verify("A","auditor","PASS","incomplete evidence")
  self.assertEqual(self.d.verify("A","auditor","FAIL","incomplete evidence")["status"],"FAILED")
 def test_submit_rejects_malformed_hash_fields(self):
  claim=self.d.claim("agent-a",30)
  bad=dict(FULL_EVIDENCE); bad["base_sha"]="nothex"
  with self.assertRaises(RuntimeErrorBase): self.d.submit("A","agent-a",claim["claim_token"],bad)
  bad2=dict(FULL_EVIDENCE); bad2["patch_sha256"]="deadbeef"
  with self.assertRaises(RuntimeErrorBase): self.d.submit("A","agent-a",claim["claim_token"],bad2)
  self.d.submit("A","agent-a",claim["claim_token"],dict(FULL_EVIDENCE))
  self.assertEqual(self.d.verify("A","auditor","PASS","complete and well-formed")["status"],"DONE")
 def test_reopen_failed_task_for_new_attempt(self):
  claim=self.d.claim("agent-a",30)
  self.d.submit("A","agent-a",claim["claim_token"],dict(FULL_EVIDENCE))
  self.d.verify("A","auditor","FAIL","attempt 1 rejected")
  with self.assertRaises(RuntimeErrorBase): self.d.reopen("A","")
  self.assertEqual(self.d.reopen("A","operator")["status"],"READY")
  with self.assertRaises(RuntimeErrorBase): self.d.reopen("A","operator")
  again=self.d.claim("agent-a",30,"A")
  self.assertEqual(again["task_id"],"A")
  self.assertEqual(again["attempt"],2)
 def test_reopen_rejected_from_live_and_terminal_states(self):
  claim=self.d.claim("agent-a",30,"A")
  with self.assertRaises(RuntimeErrorBase): self.d.reopen("A","operator")
  self.d.submit("A","agent-a",claim["claim_token"],dict(FULL_EVIDENCE))
  with self.assertRaises(RuntimeErrorBase): self.d.reopen("A","operator")
  self.d.verify("A","auditor","PASS","done")
  with self.assertRaises(RuntimeErrorBase): self.d.reopen("A","operator")
  b=self.d.claim("agent-b",30,"B")
  self.d.submit("B","agent-b",b["claim_token"],dict(FULL_EVIDENCE))
  self.d.verify("B","auditor","BLOCKED","external block")
  self.assertEqual(self.d.reopen("B","operator")["status"],"READY")
 def test_expired_lease_recovers(self):
  self.d.claim("agent-a",10)
  with self.d.connect() as c: c.execute("UPDATE tasks SET lease_until=? WHERE id='A'",(time.time()-1,))
  self.assertEqual(self.d.recover(),["A"])
  self.assertEqual(self.d.status()[0]["status"],"READY")
 def test_heartbeat_requires_owner(self):
  claim=self.d.claim("agent-a",30)
  with self.assertRaises(RuntimeErrorBase): self.d.heartbeat("A","agent-b","wrong",30)
  with self.assertRaises(RuntimeErrorBase): self.d.heartbeat("A","agent-a","wrong",30)
  self.assertIn("lease_until",self.d.heartbeat("A","agent-a",claim["claim_token"],30))
if __name__=="__main__": unittest.main()
