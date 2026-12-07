#!/usr/bin/env python3
"""Local-first, lease-based task dispatcher for master issue #118.

This MVP coordinates task ownership and evidence; it deliberately does not execute
untrusted repository code or claim that a task is complete merely because it was submitted.
Python 3.10+, standard library only.
"""
from __future__ import annotations
import argparse, json, os, re, sqlite3, sys, time, uuid
from pathlib import Path

SHA40 = re.compile(r"^[0-9a-f]{40}$")
SHA64 = re.compile(r"^[0-9a-f]{64}$")


def check_evidence(evidence, require_full):
 """Validate submission evidence as data.

 Always required: base_sha (40-hex) and a non-empty test_results list of strings.
 head_sha (40-hex) and patch_sha256 (64-hex) are format-checked whenever present.
 With require_full=True (PASS verdict gate) head_sha and patch_sha256 become
 mandatory, so a task cannot reach DONE on evidence without the exact commit
 it was verified on and the digest of the patch that was verified.
 """
 if not isinstance(evidence, dict):
  raise RuntimeErrorBase("evidence must be an object")
 if not isinstance(evidence.get("base_sha"), str) or not SHA40.fullmatch(evidence["base_sha"]):
  raise RuntimeErrorBase("evidence.base_sha must be a 40-hex commit SHA")
 tr = evidence.get("test_results")
 if not isinstance(tr, list) or not tr or not all(isinstance(x, str) and x.strip() for x in tr):
  raise RuntimeErrorBase("evidence.test_results must be a non-empty list of strings")
 if "head_sha" in evidence and (not isinstance(evidence["head_sha"], str) or not SHA40.fullmatch(evidence["head_sha"])):
  raise RuntimeErrorBase("evidence.head_sha must be a 40-hex commit SHA")
 if "patch_sha256" in evidence and (not isinstance(evidence["patch_sha256"], str) or not SHA64.fullmatch(evidence["patch_sha256"])):
  raise RuntimeErrorBase("evidence.patch_sha256 must be a 64-hex digest")
 if require_full:
  if "head_sha" not in evidence:
   raise RuntimeErrorBase("PASS requires evidence.head_sha (exact verified commit)")
  if "patch_sha256" not in evidence:
   raise RuntimeErrorBase("PASS requires evidence.patch_sha256 (verified patch digest)")

TERMINAL = {"DONE", "CANCELLED", "SUPERSEDED"}
CLAIMABLE = {"READY", "DISCOVERED"}
SCHEMA = """
CREATE TABLE IF NOT EXISTS tasks (
 id TEXT PRIMARY KEY, title TEXT NOT NULL, status TEXT NOT NULL,
 depends_on TEXT NOT NULL, worker TEXT, claim_token TEXT, lease_until REAL, attempt INTEGER NOT NULL DEFAULT 0,
 evidence TEXT, verdict TEXT, updated REAL NOT NULL
);
CREATE TABLE IF NOT EXISTS events (
 seq INTEGER PRIMARY KEY AUTOINCREMENT, task_id TEXT NOT NULL, at REAL NOT NULL,
 actor TEXT NOT NULL, event TEXT NOT NULL, payload TEXT NOT NULL
);
"""

class RuntimeErrorBase(Exception): pass

class Dispatcher:
 def __init__(self, db: Path, tasks_file: Path):
  self.db=db; self.tasks_file=tasks_file
  self.db.parent.mkdir(parents=True, exist_ok=True)
  with self.connect() as c: c.executescript(SCHEMA)
  self.sync_tasks()

 def connect(self):
  c=sqlite3.connect(self.db, timeout=15, isolation_level=None)
  c.row_factory=sqlite3.Row
  c.execute("PRAGMA journal_mode=WAL")
  c.execute("PRAGMA foreign_keys=ON")
  return c

 def sync_tasks(self):
  data=json.loads(self.tasks_file.read_text(encoding="utf-8"))
  now=time.time()
  with self.connect() as c:
   c.execute("BEGIN IMMEDIATE")
   for t in data["tasks"]:
    c.execute("""INSERT INTO tasks(id,title,status,depends_on,updated)
      VALUES(?,?,?,?,?) ON CONFLICT(id) DO UPDATE SET title=excluded.title,
      depends_on=excluded.depends_on, updated=excluded.updated""",
      (t["id"],t["title"],t["status"],json.dumps(t.get("depends_on",[])),now))
   c.commit()

 def event(self,c,task,actor,event,payload):
  c.execute("INSERT INTO events(task_id,at,actor,event,payload) VALUES(?,?,?,?,?)",
   (task,time.time(),actor,event,json.dumps(payload,sort_keys=True)))

 def recover(self):
  now=time.time(); changed=[]
  with self.connect() as c:
   c.execute("BEGIN IMMEDIATE")
   rows=c.execute("SELECT id,worker FROM tasks WHERE status='CLAIMED' AND lease_until<?",(now,)).fetchall()
   for r in rows:
    c.execute("UPDATE tasks SET status='READY',worker=NULL,claim_token=NULL,lease_until=NULL,updated=? WHERE id=?",(now,r["id"]))
    self.event(c,r["id"],"runtime","LEASE_EXPIRED",{"previous_worker":r["worker"]})
    changed.append(r["id"])
   c.commit()
  return changed

 def reopen(self,task,actor):
  """Return a FAILED or BLOCKED task to READY so a new attempt can claim it.

  Retry gap closure: without this transition a FAIL verdict (or BLOCKED) is a
  dead end — the task cannot be re-claimed and the FSM has no path out.
  Attempt count is preserved (it is the history, not a property of one try).
  Reopen is forbidden from DONE/CANCELLED/SUPERSEDED: terminal states stay
  terminal, and from CLAIMED/SUBMITTED: live claims and pending submissions
  must finish their own lifecycle (recover/verify), not be discarded silently.
  """
  if not actor.strip(): raise RuntimeErrorBase("actor required")
  now=time.time()
  with self.connect() as c:
   c.execute("BEGIN IMMEDIATE")
   row=c.execute("SELECT status,attempt FROM tasks WHERE id=?",(task,)).fetchone()
   if not row: c.rollback(); raise RuntimeErrorBase("unknown task")
   if row["status"] not in {"FAILED","BLOCKED"}:
    c.rollback(); raise RuntimeErrorBase(f"reopen allowed only from FAILED/BLOCKED, not {row['status']}")
   c.execute("UPDATE tasks SET status='READY',verdict=NULL,worker=NULL,claim_token=NULL,lease_until=NULL,evidence=NULL,updated=? WHERE id=?",(now,task))
   self.event(c,task,actor,"REOPENED",{"previous_status":"FAILED" if row["status"]=="FAILED" else "BLOCKED","attempt":row["attempt"]})
   c.commit()
  return {"task_id":task,"status":"READY","attempt":row["attempt"]}

 def claim(self,worker,lease,task_id=None):
  if not worker.strip() or lease<10 or lease>3600: raise RuntimeErrorBase("worker required; lease must be 10..3600 seconds")
  self.recover(); now=time.time()
  with self.connect() as c:
   c.execute("BEGIN IMMEDIATE")
   if task_id:
    rows=c.execute("SELECT * FROM tasks WHERE id=? AND status IN ('READY','DISCOVERED') ORDER BY id",(task_id,)).fetchall()
   else:
    rows=c.execute("SELECT * FROM tasks WHERE status IN ('READY','DISCOVERED') ORDER BY id").fetchall()
   for t in rows:
    deps=json.loads(t["depends_on"])
    if deps:
     marks=",".join("?" for _ in deps)
     done={r["id"] for r in c.execute(f"SELECT id FROM tasks WHERE id IN ({marks}) AND status='DONE'",deps)}
     if len(done)!=len(deps): continue
    token=uuid.uuid4().hex
    c.execute("UPDATE tasks SET status='CLAIMED',worker=?,claim_token=?,lease_until=?,attempt=attempt+1,updated=? WHERE id=?",
      (worker,token,now+lease,now,t["id"]))
    self.event(c,t["id"],worker,"CLAIMED",{"lease_until":now+lease,"attempt":t["attempt"]+1,"token":token})
    c.commit()
    return {"task_id":t["id"],"worker":worker,"lease_until":now+lease,"attempt":t["attempt"]+1,"claim_token":token}
   c.rollback()
  return None

 def heartbeat(self,task,worker,token,lease):
  if lease<10 or lease>3600: raise RuntimeErrorBase("lease must be 10..3600 seconds")
  now=time.time()
  with self.connect() as c:
   c.execute("BEGIN IMMEDIATE")
   cur=c.execute("UPDATE tasks SET lease_until=?,updated=? WHERE id=? AND status='CLAIMED' AND worker=? AND claim_token=? AND lease_until>=?",
    (now+lease,now,task,worker,token,now))
   if cur.rowcount!=1: c.rollback(); raise RuntimeErrorBase("no live lease owned by this worker")
   self.event(c,task,worker,"HEARTBEAT",{"lease_until":now+lease}); c.commit()
  return {"task_id":task,"lease_until":now+lease}

 def submit(self,task,worker,token,evidence):
  check_evidence(evidence, require_full=False)
  now=time.time()
  with self.connect() as c:
   c.execute("BEGIN IMMEDIATE")
   cur=c.execute("UPDATE tasks SET status='SUBMITTED',evidence=?,claim_token=NULL,lease_until=NULL,updated=? WHERE id=? AND status='CLAIMED' AND worker=? AND claim_token=? AND lease_until>=?",
    (json.dumps(evidence,sort_keys=True),now,task,worker,token,now))
   if cur.rowcount!=1: c.rollback(); raise RuntimeErrorBase("no live lease owned by this worker")
   self.event(c,task,worker,"SUBMITTED",evidence); c.commit()
  return {"task_id":task,"status":"SUBMITTED"}

 def verify(self,task,auditor,verdict,notes):
  if verdict not in {"PASS","FAIL","BLOCKED"}: raise RuntimeErrorBase("verdict must be PASS, FAIL, or BLOCKED")
  with self.connect() as c:
   c.execute("BEGIN IMMEDIATE")
   row=c.execute("SELECT worker,status,evidence FROM tasks WHERE id=?",(task,)).fetchone()
   if not row or row["status"]!="SUBMITTED": c.rollback(); raise RuntimeErrorBase("task is not SUBMITTED")
   if auditor==row["worker"]: c.rollback(); raise RuntimeErrorBase("independent auditor must differ from executor")
   if verdict=="PASS":
    try:
     stored=json.loads(row["evidence"] or "")
    except json.JSONDecodeError:
     raise RuntimeErrorBase("PASS requires valid stored evidence JSON")
    check_evidence(stored, require_full=True)
   status={"PASS":"DONE","FAIL":"FAILED","BLOCKED":"BLOCKED"}[verdict]
   c.execute("UPDATE tasks SET status=?,verdict=?,updated=? WHERE id=?",(status,verdict,time.time(),task))
   self.event(c,task,auditor,"VERIFIED",{"verdict":verdict,"notes":notes}); c.commit()
  return {"task_id":task,"status":status,"verdict":verdict}

 def status(self):
  with self.connect() as c:
   rows=c.execute("SELECT id,title,status,worker,lease_until,attempt,verdict FROM tasks ORDER BY id").fetchall()
   return [dict(r) for r in rows]

def main(argv=None):
 p=argparse.ArgumentParser(description=__doc__); p.add_argument("--db",default=".state/master118.sqlite3")
 p.add_argument("--tasks",default="execution/master-118/tasks.json")
 sub=p.add_subparsers(dest="cmd",required=True)
 q=sub.add_parser("claim"); q.add_argument("--worker",required=True); q.add_argument("--lease",type=int,default=300); q.add_argument("--task-id")
 q=sub.add_parser("heartbeat"); q.add_argument("task"); q.add_argument("--worker",required=True); q.add_argument("--token",required=True); q.add_argument("--lease",type=int,default=300)
 q=sub.add_parser("submit"); q.add_argument("task"); q.add_argument("--worker",required=True); q.add_argument("--token",required=True); q.add_argument("--evidence",required=True)
 q=sub.add_parser("verify"); q.add_argument("task"); q.add_argument("--auditor",required=True); q.add_argument("--verdict",required=True); q.add_argument("--notes",default="")
 q=sub.add_parser("reopen"); q.add_argument("task"); q.add_argument("--actor",required=True)
 sub.add_parser("recover"); sub.add_parser("status")
 a=p.parse_args(argv); d=Dispatcher(Path(a.db),Path(a.tasks))
 try:
  if a.cmd=="claim": out=d.claim(a.worker,a.lease,a.task_id)
  elif a.cmd=="heartbeat": out=d.heartbeat(a.task,a.worker,a.token,a.lease)
  elif a.cmd=="submit": out=d.submit(a.task,a.worker,a.token,json.loads(Path(a.evidence).read_text()))
  elif a.cmd=="verify": out=d.verify(a.task,a.auditor,a.verdict,a.notes)
  elif a.cmd=="reopen": out=d.reopen(a.task,a.actor)
  elif a.cmd=="recover": out={"recovered":d.recover()}
  else: out=d.status()
  print(json.dumps(out,ensure_ascii=False,indent=2)); return 0
 except (RuntimeErrorBase,ValueError,KeyError,json.JSONDecodeError) as e:
  print(json.dumps({"error":str(e)}),file=sys.stderr); return 2

if __name__=="__main__": raise SystemExit(main())
