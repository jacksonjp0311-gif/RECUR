"""Reviewed, bounded exact rational polynomial interpolation; no stored code."""
import hashlib,json,sqlite3,time
from fractions import Fraction
from math_reference import rational,canonical
from math_library import receipt

PROCEDURE_ID='lagrange-rational-interpolation-v1'
CERTIFICATE_ID='lagrange-basis-and-uniqueness-v1'
MAX_NODES=16

def _parse_nodes(nodes):
    if not isinstance(nodes,list) or not 2<=len(nodes)<=MAX_NODES:
        raise ValueError('interpolation requires 2..16 nodes')
    parsed=[]
    for pair in nodes:
        if not isinstance(pair,(list,tuple)) or len(pair)!=2:
            raise ValueError('each node must be an (x,y) pair')
        parsed.append((rational(pair[0]),rational(pair[1])))
    xs=[x for x,_ in parsed]
    if len(set(xs))!=len(xs): raise ValueError('interpolation x nodes must be distinct')
    return parsed

def lagrange_coefficients(nodes):
    """Return ascending canonical rational coefficients, degree <= node_count-1."""
    pts=_parse_nodes(nodes)
    total=[Fraction(0)]
    for i,(xi,yi) in enumerate(pts):
        basis=[Fraction(1)];den=Fraction(1)
        for j,(xj,_) in enumerate(pts):
            if i==j: continue
            nxt=[Fraction(0)]*(len(basis)+1)
            for k,c in enumerate(basis):nxt[k]-=xj*c;nxt[k+1]+=c
            basis=nxt;den*=xi-xj
        scale=yi/den
        if len(total)<len(basis):total.extend([Fraction(0)]*(len(basis)-len(total)))
        for k,c in enumerate(basis):total[k]+=scale*c
    total=canonical(total)
    return [str(c) for c in total]

def evaluate(coefficients,x):
    q=x if isinstance(x,Fraction) else rational(x);y=Fraction(0)
    for c in reversed(coefficients):y=y*q+Fraction(c)
    return y

def _key():return hashlib.sha256(PROCEDURE_ID.encode()).hexdigest()

def verify_certificate(certificate):
    if not isinstance(certificate,dict):return False
    expected={'procedure_id':PROCEDURE_ID,'certificate_id':CERTIFICATE_ID,
      'identity':'P(x)=sum_i y_i product_{j!=i}((x-x_j)/(x_i-x_j))',
      'basis_property':'L_i(x_j)=1 when i=j and 0 otherwise',
      'uniqueness_argument':'Any two degree<=m-1 interpolants differ by a degree<=m-1 polynomial with m distinct roots, hence are identical.',
      'sample_nodes':[[0,1],[1,3],[2,7]],'sample_coefficients':['1','1','1']}
    if certificate!=expected:return False
    try:
        return lagrange_coefficients(certificate['sample_nodes'])==certificate['sample_coefficients']
    except (ValueError,ZeroDivisionError):return False

def candidate_certificate():
    return {'procedure_id':PROCEDURE_ID,'certificate_id':CERTIFICATE_ID,
      'identity':'P(x)=sum_i y_i product_{j!=i}((x-x_j)/(x_i-x_j))',
      'basis_property':'L_i(x_j)=1 when i=j and 0 otherwise',
      'uniqueness_argument':'Any two degree<=m-1 interpolants differ by a degree<=m-1 polynomial with m distinct roots, hence are identical.',
      'sample_nodes':[[0,1],[1,3],[2,7]],'sample_coefficients':['1','1','1']}

class PolynomialInterpolationLibrary:
    def __init__(self,path):
        self.db=sqlite3.connect(path)
        self.db.execute('CREATE TABLE IF NOT EXISTS interpolation_reviews (revision TEXT PRIMARY KEY, procedure_id TEXT NOT NULL, certificate TEXT, source TEXT NOT NULL, decision TEXT NOT NULL, previous TEXT)')
        self.db.commit()
    def close(self):self.db.close()
    def propose(self,certificate,source):
        """Issue a non-mutating review receipt; admission remains a separate human action."""
        if not isinstance(source,str) or not 1<=len(source)<=300:raise ValueError('review metadata out of scope')
        valid=verify_certificate(certificate)
        return receipt(operation='polynomial_interpolation_candidate_proposal',status='pass' if valid else 'fail',procedure_id=PROCEDURE_ID,certificate=certificate,source=source,decision='pending_human' if valid else 'rejected_invalid_certificate')
    def latest(self):
        return self.db.execute('SELECT revision,decision,certificate FROM interpolation_reviews WHERE decision IN (\'admit\',\'revoke\') ORDER BY rowid DESC LIMIT 1').fetchone()
    def review(self,certificate,source,decision):
        if decision not in ('admit','reject','revoke') or not isinstance(source,str) or not 1<=len(source)<=300:
            raise ValueError('review metadata out of scope')
        cert=certificate if decision=='admit' else None
        valid=decision!='admit' or verify_certificate(cert)
        if not valid:return receipt(operation='polynomial_interpolation_review',status='fail',procedure_id=PROCEDURE_ID,decision=decision,certificate=cert)
        old=self.latest();prev=old[0] if old else None
        body={'procedure_id':PROCEDURE_ID,'certificate':cert,'source':source,'decision':decision,'previous':prev}
        rev=hashlib.sha256(json.dumps(body,sort_keys=True,separators=(',',':')).encode()).hexdigest()
        with self.db:self.db.execute('INSERT INTO interpolation_reviews VALUES (?,?,?,?,?,?)',(rev,PROCEDURE_ID,json.dumps(cert,sort_keys=True) if cert else None,source,decision,prev))
        return receipt(operation='polynomial_interpolation_review',status='pass',revision=rev,**body)
    def query(self,nodes):
        start=time.perf_counter_ns();pts=_parse_nodes(nodes)
        row=self.latest()
        if row is None or row[1]=='revoke':
            return receipt(operation='rational_polynomial_interpolation',status='miss',nodes=[[str(x),str(y)] for x,y in pts],coefficients=None,elapsed_ns=time.perf_counter_ns()-start)
        cert=json.loads(row[2])
        if not verify_certificate(cert):
            return receipt(operation='rational_polynomial_interpolation',status='invalid_record',nodes=[[str(x),str(y)] for x,y in pts],coefficients=None,elapsed_ns=time.perf_counter_ns()-start)
        coeff=lagrange_coefficients([[str(x),str(y)] for x,y in pts])
        valid=len(coeff)<=len(pts) and all(evaluate(coeff,x)==y for x,y in pts)
        if not valid:return receipt(operation='rational_polynomial_interpolation',status='invalid_record',nodes=[[str(x),str(y)] for x,y in pts],coefficients=None,elapsed_ns=time.perf_counter_ns()-start)
        return receipt(operation='rational_polynomial_interpolation',status='pass',nodes=[[str(x),str(y)] for x,y in pts],coefficients=coeff,degree=len(coeff)-1,revision=row[0],elapsed_ns=time.perf_counter_ns()-start)
