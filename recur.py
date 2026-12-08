"""RECUR v0.1 research CLI: bounded mathematical identities only."""
import argparse,json,pathlib,time,hashlib
OPS={'sum_integers':(1,lambda n:n*(n+1)//2),'sum_squares':(2,lambda n:n*(n+1)*(2*n+1)//6),'sum_cubes':(3,lambda n:(n*(n+1)//2)**2)}
def query(kind,n):
 t=time.perf_counter_ns(); op=OPS.get(kind)
 if op is None or type(n)!=int or not 0<=n<=100000: result={'status':'abstain','value':None}
 else: result={'status':'computed','value':op[1](n)}
 row={'schema':'recur.math.v1','operation':kind,'n':n,**result,'elapsed_ns':time.perf_counter_ns()-t}
 row['receipt_sha256']=hashlib.sha256(json.dumps(row,sort_keys=True).encode()).hexdigest();return row
if __name__=='__main__':
 parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('operation');parser.add_argument('n',type=int);args=parser.parse_args();print(json.dumps(query(args.operation,args.n)))
