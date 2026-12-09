"""Reviewed, bounded rational polynomial certificates. Local arithmetic only."""
import sqlite3,json,time
from math_reference import poly,canonical,identity,rational
from math_library import receipt

def normalize(c):return list(map(str,canonical(poly(c))))
class PolynomialLibrary:
    def __init__(self,path):
        self.db=sqlite3.connect(path)
        self.db.execute('CREATE TABLE IF NOT EXISTS polynomial_identities (p TEXT PRIMARY KEY,a TEXT NOT NULL,b TEXT NOT NULL)');self.db.commit()
    def close(self):self.db.close()
    def admit(self,a,b,c):
        a,b,c=map(normalize,(a,b,c));t=time.perf_counter_ns();ok=identity(a,b,c)
        if ok:
            with self.db:self.db.execute('INSERT OR IGNORE INTO polynomial_identities VALUES (?,?,?)',(json.dumps(c),json.dumps(a),json.dumps(b)))
        return receipt(operation='reviewed_polynomial_admission',status='pass' if ok else 'fail',coefficients=c,elapsed_ns=time.perf_counter_ns()-t)
    def query(self,c,x):
        t=time.perf_counter_ns();c=normalize(c);x=rational(x);row=self.db.execute('SELECT a,b FROM polynomial_identities WHERE p=?',(json.dumps(c),)).fetchone()
        status='miss';value=None
        if row:
            a,b=map(json.loads,row);status='invalid_record'
            if identity(a,b,c):
                def evaluate(p):
                    y=0
                    for z in reversed(poly(p)):y=y*x+z
                    return y
                value=str(evaluate(a)*evaluate(b));status='pass'
        return receipt(operation='polynomial_evaluate',status=status,coefficients=c,x=str(x),value=value,elapsed_ns=time.perf_counter_ns()-t)
