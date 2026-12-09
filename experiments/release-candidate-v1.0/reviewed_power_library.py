"""Versioned reviewed power-sum records, independent of the live database."""
import sqlite3,json,hashlib
from math_library import verify,evaluate,receipt
def digest(obj):
 return hashlib.sha256(json.dumps(obj,sort_keys=True,separators=(",",":")).encode()).hexdigest()
class ReviewedPowerLibrary:
 def __init__(self,path):
  self.db=sqlite3.connect(path)
  self.db.execute("CREATE TABLE IF NOT EXISTS revisions (id TEXT PRIMARY KEY, power INTEGER, coeff TEXT, source TEXT, decision TEXT, previous TEXT)")
  self.db.commit()
 def close(self):self.db.close()
 def latest(self,p):
  return self.db.execute("SELECT id,coeff,decision FROM revisions WHERE power=? ORDER BY rowid DESC LIMIT 1",(p,)).fetchone()
 def review(self,p,coeff,source,decision):
  if decision not in ("admit","reject","revoke") or not isinstance(source,str) or not 1<=len(source)<=300:raise ValueError("review metadata required")
  if type(p) is not int or not 1<=p<=8:raise ValueError("power")
  if decision=="admit" and not verify(p,coeff):raise ValueError("invalid certificate")
  if decision!="admit":coeff=None
  with self.db:
   self.db.execute("BEGIN IMMEDIATE")
   old=self.latest(p)
   record=dict(power=p,coefficients=coeff,source=source,decision=decision,previous=old[0] if old else None)
   key=digest(record)
   self.db.execute("INSERT INTO revisions VALUES (?,?,?,?,?,?)",(key,p,json.dumps(coeff),source,decision,record["previous"]))
  return receipt(operation="reviewed_power_revision",status="pass",revision=key,**record)
 def query(self,p,n):
  if type(p) is not int or not 1<=p<=8 or type(n) is not int or not 0<=n<=1000000:raise ValueError("out of scope")
  rows=self.db.execute("SELECT id,coeff,decision FROM revisions WHERE power=? AND decision IN ('admit','revoke') ORDER BY rowid DESC LIMIT 1",(p,)).fetchone()
  if not rows or rows[2]=="revoke":return receipt(operation="reviewed_power_query",status="miss",power=p,n=n,value=None)
  c=json.loads(rows[1])
  if not verify(p,c):return receipt(operation="reviewed_power_query",status="invalid_record",power=p,n=n,value=None)
  return receipt(operation="reviewed_power_query",status="pass",power=p,n=n,value=evaluate(c,n),revision=rows[0])
