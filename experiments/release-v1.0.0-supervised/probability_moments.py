"""Review-gated exact finite-distribution probability and moment certificates."""
import hashlib,json,sqlite3,time
from fractions import Fraction
from math_reference import rational
from math_library import receipt

def _normalize(values,weights):
    if not isinstance(values,list) or not isinstance(weights,list) or not 1<=len(values)<=256 or len(values)!=len(weights):raise ValueError('finite support and equal weight arrays required')
    xs=[rational(v) for v in values];ws=[rational(w) for w in weights]
    if any(w<0 for w in ws) or sum(ws)!=1:raise ValueError('probability weights must be nonnegative and sum exactly to one')
    return list(map(str,xs)),list(map(str,ws))
def moment_certificate(values,weights):
    xs,ws=_normalize(values,weights);x=list(map(Fraction,xs));w=list(map(Fraction,ws))
    mean=sum(a*p for a,p in zip(x,w));second=sum(a*a*p for a,p in zip(x,w));variance=second-mean*mean
    positive_support=[a for a,p in zip(x,w) if p>0]
    return {'total_probability':'1','expectation':str(mean),'second_moment':str(second),'variance':str(variance),'minimum':str(min(positive_support)),'maximum':str(max(positive_support))}
def verify_moment_certificate(values,weights,certificate):
    return isinstance(certificate,dict) and certificate==moment_certificate(values,weights)
def _key(values,weights):
    return hashlib.sha256(json.dumps({'values':values,'weights':weights},sort_keys=True,separators=(',',':')).encode()).hexdigest()
class ProbabilityMomentsLibrary:
    def __init__(self,path):
        self.db=sqlite3.connect(path)
        self.db.execute('CREATE TABLE IF NOT EXISTS probability_revisions (id TEXT PRIMARY KEY, object_key TEXT NOT NULL, values_json TEXT NOT NULL, weights_json TEXT NOT NULL, certificate TEXT, source TEXT NOT NULL, decision TEXT NOT NULL, previous TEXT)')
        self.db.commit()
    def close(self):self.db.close()
    def review(self,values,weights,certificate,source,decision):
        xs,ws=_normalize(values,weights)
        if decision not in ('admit','reject','revoke') or not isinstance(source,str) or not 1<=len(source)<=300:raise ValueError('review metadata required')
        cert=None if decision!='admit' else certificate
        if decision=='admit' and not verify_moment_certificate(xs,ws,cert):
            return receipt(operation='probability_moments_review',status='fail',decision=decision,values=xs,weights=ws,certificate=cert)
        key=_key(xs,ws)
        with self.db:
            row=self.db.execute('SELECT id FROM probability_revisions WHERE object_key=? ORDER BY rowid DESC LIMIT 1',(key,)).fetchone()
            body={'object_key':key,'values':xs,'weights':ws,'certificate':cert,'source':source,'decision':decision,'previous':row[0] if row else None}
            rev=hashlib.sha256(json.dumps(body,sort_keys=True,separators=(',',':')).encode()).hexdigest()
            self.db.execute('INSERT INTO probability_revisions VALUES (?,?,?,?,?,?,?,?)',(rev,key,json.dumps(xs),json.dumps(ws),json.dumps(cert),source,decision,body['previous']))
        return receipt(operation='probability_moments_review',status='pass',revision=rev,**body)
    def query(self,values,weights):
        t=time.perf_counter_ns()
        xs,ws=_normalize(values,weights);key=_key(xs,ws)
        row=self.db.execute("SELECT id,certificate,decision FROM probability_revisions WHERE object_key=? AND decision IN ('admit','revoke') ORDER BY rowid DESC LIMIT 1",(key,)).fetchone()
        if row is None or row[2]=='revoke':return receipt(operation='probability_moments',status='miss',values=xs,weights=ws,certificate=None,elapsed_ns=time.perf_counter_ns()-t)
        cert=json.loads(row[1])
        if not verify_moment_certificate(xs,ws,cert):return receipt(operation='probability_moments',status='invalid_record',values=xs,weights=ws,certificate=None,elapsed_ns=time.perf_counter_ns()-t)
        return receipt(operation='probability_moments',status='pass',values=xs,weights=ws,certificate=cert,revision=row[0],elapsed_ns=time.perf_counter_ns()-t)
