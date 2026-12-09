"""RECUR: finite arithmetic polynomial certificates, no external execution."""
import argparse, hashlib, json, math, sqlite3, time
from fractions import Fraction
from pathlib import Path

VERSION='0.2.0'
def verify(power, coefficients):
    if type(power) is not int or not 1 <= power <= 8: raise ValueError('power must be 1..8')
    if not isinstance(coefficients,list) or len(coefficients)!=power+2: raise ValueError('wrong coefficient count')
    if any(not isinstance(v,str) or len(v)>40 for v in coefficients): raise ValueError('bounded rational strings required')
    c=[Fraction(v) for v in coefficients]
    if c[0]!=0: return False
    # Prove P(n)-P(n-1)=n**power coefficient by coefficient.
    for j in range(power+1):
        d=sum(c[k]*math.comb(k,j)*(-1)**(k-j+1) for k in range(j+1,len(c)))
        if d != int(j==power): return False
    return True

def evaluate(coefficients,n):
    value=Fraction(0)
    for c in reversed(coefficients): value=value*n+Fraction(c)
    if value.denominator!=1: raise ValueError('noninteger result')
    return value.numerator

def receipt(**fields):
    row={'schema':'recur.math.v2','version':VERSION,**fields}
    row['receipt_sha256']=hashlib.sha256(json.dumps(row,sort_keys=True,separators=(',',':')).encode()).hexdigest()
    return row

class Library:
    def __init__(self,path):
        self.db=sqlite3.connect(path)
        self.db.execute('CREATE TABLE IF NOT EXISTS formulas(power INTEGER PRIMARY KEY, coefficients TEXT NOT NULL)')
        self.db.execute('CREATE TABLE IF NOT EXISTS events(event_id INTEGER PRIMARY KEY, body TEXT NOT NULL)')
        self.db.commit()
    def record(self,row):
        with self.db:self.db.execute('INSERT INTO events(body) VALUES (?)',(json.dumps(row),))
        return row
    def admit(self,power,coefficients):
        t=time.perf_counter_ns(); valid=verify(power,coefficients)
        if valid:
            with self.db:self.db.execute('INSERT OR REPLACE INTO formulas VALUES (?,?)',(power,json.dumps(coefficients)))
        return self.record(receipt(operation='reviewed_math_admission',power=power,status='pass' if valid else 'fail',elapsed_ns=time.perf_counter_ns()-t))
    def query(self,power,n):
        t=time.perf_counter_ns()
        if type(power) is not int or not 1<=power<=8 or type(n) is not int or not 0<=n<=1000000:raise ValueError('out of mathematical scope')
        row=self.db.execute('SELECT coefficients FROM formulas WHERE power=?',(power,)).fetchone()
        if row is None: return self.record(receipt(operation='power_sum',power=power,n=n,status='miss',value=None,elapsed_ns=time.perf_counter_ns()-t))
        c=json.loads(row[0]); valid=verify(power,c)
        if not valid:return self.record(receipt(operation='power_sum',power=power,n=n,status='invalid_record',value=None,elapsed_ns=time.perf_counter_ns()-t))
        return self.record(receipt(operation='power_sum',power=power,n=n,status='pass',value=evaluate(c,n),elapsed_ns=time.perf_counter_ns()-t))
    def close(self):self.db.close()

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--db',required=True);sub=p.add_subparsers(dest='cmd',required=True)
    q=sub.add_parser('query');q.add_argument('power',type=int);q.add_argument('n',type=int)
    a=sub.add_parser('review');a.add_argument('power',type=int);a.add_argument('coefficients',nargs='+')
    args=p.parse_args();lib=Library(args.db)
    try: print(json.dumps(lib.query(args.power,args.n) if args.cmd=='query' else lib.admit(args.power,args.coefficients)))
    finally:lib.close()
