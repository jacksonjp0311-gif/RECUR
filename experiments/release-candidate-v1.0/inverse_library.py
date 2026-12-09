"""Reviewed exact inverse certificates for small rational matrices."""
import sqlite3,json,time
from math_library import receipt
from math_reference import matrix,rational

def normalized(a):return [[str(v) for v in row] for row in matrix(a)]
def verify_inverse(a,b):
    a,b=matrix(a),matrix(b);n=len(a)
    return len(a[0])==len(b)==len(b[0])==n and all(sum(a[i][k]*b[k][j] for k in range(n))==int(i==j) for i in range(n) for j in range(n))
class InverseLibrary:
    def __init__(self,path):
        self.db=sqlite3.connect(path);self.db.execute('CREATE TABLE IF NOT EXISTS inverse_certificates (a TEXT PRIMARY KEY, b TEXT NOT NULL)');self.db.commit()
    def close(self):self.db.close()
    def admit(self,a,b):
        t=time.perf_counter_ns();a,b=normalized(a),normalized(b);ok=verify_inverse(a,b)
        if ok:
            with self.db:self.db.execute('INSERT OR IGNORE INTO inverse_certificates VALUES (?,?)',(json.dumps(a),json.dumps(b)))
        return receipt(operation='reviewed_inverse_admission',status='pass' if ok else 'fail',matrix=a,elapsed_ns=time.perf_counter_ns()-t)
    def query(self,a,y):
        t=time.perf_counter_ns();a=normalized(a);n=len(a)
        if not isinstance(y,list) or len(y)!=n:raise ValueError('vector dimension mismatch')
        y=list(map(rational,y));row=self.db.execute('SELECT b FROM inverse_certificates WHERE a=?',(json.dumps(a),)).fetchone();status='miss';value=None
        if row:
            b=json.loads(row[0]);status='invalid_record'
            if verify_inverse(a,b):
                b=matrix(b);value=[str(sum(b[i][j]*y[j] for j in range(n))) for i in range(n)];status='pass'
        return receipt(operation='linear_solve',status=status,matrix=a,rhs=list(map(str,y)),value=value,elapsed_ns=time.perf_counter_ns()-t)
