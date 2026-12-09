"""Review-gated exact derivative and rational polynomial integral certificates."""
import hashlib,json,sqlite3,time
from fractions import Fraction
from math_reference import canonical,poly,rational
from math_library import receipt

def _coeffs(values): return list(map(str,canonical(poly(values))))
def derivative_certificate(coefficients):
    c=list(map(Fraction,_coeffs(coefficients)))
    return [str((i+1)*c[i+1]) for i in range(len(c)-1)] or ['0']
def antiderivative_certificate(coefficients):
    c=list(map(Fraction,_coeffs(coefficients)))
    if len(c)>16: raise ValueError('integrand degree must be at most 15 for the bounded antiderivative certificate')
    return ['0']+[str(v/(i+1)) for i,v in enumerate(c)]
def _evaluate(coefficients,x):
    y=Fraction(0)
    for v in reversed(coefficients): y=y*x+Fraction(v)
    return y
def _verify(kind,coefficients,certificate):
    if kind=='derivative': return _coeffs(certificate)==_coeffs(derivative_certificate(coefficients))
    if kind=='integral': return _coeffs(certificate)==_coeffs(antiderivative_certificate(coefficients))
    return False
def _key(kind,coefficients):
    payload={'kind':kind,'coefficients':_coeffs(coefficients)}
    return hashlib.sha256(json.dumps(payload,sort_keys=True,separators=(',',':')).encode()).hexdigest()

class PolynomialCalculusLibrary:
    def __init__(self,path):
        self.db=sqlite3.connect(path)
        self.db.execute('CREATE TABLE IF NOT EXISTS calculus_revisions (id TEXT PRIMARY KEY, kind TEXT NOT NULL, object_key TEXT NOT NULL, coefficients TEXT NOT NULL, certificate TEXT, source TEXT NOT NULL, decision TEXT NOT NULL, previous TEXT)')
        self.db.commit()
    def close(self): self.db.close()
    def _latest_revision(self,kind,key):
        return self.db.execute('SELECT id FROM calculus_revisions WHERE kind=? AND object_key=? ORDER BY rowid DESC LIMIT 1',(kind,key)).fetchone()
    def review(self,kind,coefficients,certificate,source,decision):
        coeff=_coeffs(coefficients)
        if kind not in ('derivative','integral') or decision not in ('admit','reject','revoke') or not isinstance(source,str) or not 1<=len(source)<=300:
            raise ValueError('review metadata out of scope')
        if kind=='integral' and len(coeff)>16: raise ValueError('integrand degree must be at most 15')
        cert=None if decision!='admit' else _coeffs(certificate)
        if decision=='admit' and not _verify(kind,coeff,cert):
            return receipt(operation='polynomial_calculus_review',kind=kind,status='fail',decision=decision,coefficients=coeff,certificate=cert)
        key=_key(kind,coeff)
        with self.db:
            old=self._latest_revision(kind,key)
            body={'kind':kind,'object_key':key,'coefficients':coeff,'certificate':cert,'source':source,'decision':decision,'previous':old[0] if old else None}
            rev=hashlib.sha256(json.dumps(body,sort_keys=True,separators=(',',':')).encode()).hexdigest()
            self.db.execute('INSERT INTO calculus_revisions VALUES (?,?,?,?,?,?,?,?)',(rev,kind,key,json.dumps(coeff),json.dumps(cert),source,decision,body['previous']))
        return receipt(operation='polynomial_calculus_review',status='pass',revision=rev,**body)
    def _active(self,kind,coefficients):
        coeff=_coeffs(coefficients);key=_key(kind,coeff)
        row=self.db.execute("SELECT id,certificate,decision FROM calculus_revisions WHERE kind=? AND object_key=? AND decision IN ('admit','revoke') ORDER BY rowid DESC LIMIT 1",(kind,key)).fetchone()
        if row is None or row[2]=='revoke': return coeff,None,None
        cert=json.loads(row[1])
        if not _verify(kind,coeff,cert): return coeff,None,'invalid_record'
        return coeff,(row[0],cert),'pass'
    def query_derivative(self,coefficients):
        t=time.perf_counter_ns()
        coeff,item,state=self._active('derivative',coefficients)
        if state is None:return receipt(operation='polynomial_derivative',status='miss',coefficients=coeff,derivative=None,elapsed_ns=time.perf_counter_ns()-t)
        if state=='invalid_record':return receipt(operation='polynomial_derivative',status=state,coefficients=coeff,derivative=None,elapsed_ns=time.perf_counter_ns()-t)
        return receipt(operation='polynomial_derivative',status='pass',coefficients=coeff,derivative=item[1],revision=item[0],elapsed_ns=time.perf_counter_ns()-t)
    def query_integral(self,coefficients,lower,upper):
        t=time.perf_counter_ns()
        coeff,item,state=self._active('integral',coefficients);a,b=rational(lower),rational(upper)
        if state is None:return receipt(operation='rational_polynomial_integral',status='miss',coefficients=coeff,lower=str(a),upper=str(b),value=None,elapsed_ns=time.perf_counter_ns()-t)
        if state=='invalid_record':return receipt(operation='rational_polynomial_integral',status=state,coefficients=coeff,lower=str(a),upper=str(b),value=None,elapsed_ns=time.perf_counter_ns()-t)
        antiderivative=item[1];value=_evaluate(antiderivative,b)-_evaluate(antiderivative,a)
        return receipt(operation='rational_polynomial_integral',status='pass',coefficients=coeff,lower=str(a),upper=str(b),value=str(value),revision=item[0],elapsed_ns=time.perf_counter_ns()-t)
