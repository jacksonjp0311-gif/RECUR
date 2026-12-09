"""Typed v0.9 review provenance for stores whose legacy schemas lack revision IDs."""
import hashlib,json,sqlite3

def digest(obj): return hashlib.sha256(json.dumps(obj,sort_keys=True,separators=(',',':')).encode()).hexdigest()
class ReviewProvenance:
 def __init__(self,path):
  self.db=sqlite3.connect(path)
  self.db.execute('CREATE TABLE IF NOT EXISTS v09_review_revisions (id TEXT PRIMARY KEY,tool TEXT NOT NULL,object_key TEXT NOT NULL,certificate_sha256 TEXT NOT NULL,source TEXT NOT NULL,decision TEXT NOT NULL,previous TEXT)')
  self.db.commit()
 def record(self,tool,object_key,certificate,source,decision='admit'):
  if decision not in ('admit','reject','revoke'):raise ValueError('invalid review decision')
  old=self.db.execute('SELECT id FROM v09_review_revisions WHERE tool=? AND object_key=? ORDER BY rowid DESC LIMIT 1',(tool,object_key)).fetchone()
  body={'tool':tool,'object_key':object_key,'certificate_sha256':hashlib.sha256(json.dumps(certificate,sort_keys=True,separators=(',',':')).encode()).hexdigest(),'source':source,'decision':decision,'previous':old[0] if old else None}
  rev=digest(body)
  with self.db:self.db.execute('INSERT INTO v09_review_revisions VALUES (?,?,?,?,?,?,?)',(rev,tool,object_key,body['certificate_sha256'],source,decision,body['previous']))
  return {'schema':'recur.review.v1','tool':tool,'revision':rev,**body}
 def active(self,tool,object_key):
  row=self.db.execute("SELECT id,decision FROM v09_review_revisions WHERE tool=? AND object_key=? ORDER BY rowid DESC LIMIT 1",(tool,object_key)).fetchone()
  return row[0] if row and row[1]=='admit' else None
 def close(self):self.db.close()
