import pathlib, json, sys, random, time
P=pathlib.Path(__file__).parent
DB=P/'procedure-library-v1.json'
# Fixed, reviewed mathematical identities, not executable text from records.
OPS={'sum_squares':lambda n:n*(n+1)*(2*n+1)//6,'sum_integers':lambda n:n*(n+1)//2,'sum_cubes':lambda n:(n*(n+1)//2)**2}
POWER={'sum_squares':2,'sum_integers':1,'sum_cubes':3}
def direct(k,n):return sum(i**POWER[k] for i in range(1,n+1))
if sys.argv[1]=='seed':
 assert not DB.exists()
 rows=[]
 for k,f in OPS.items():
  assert all(f(n)==direct(k,n) for n in range(101))
  rows.append({'id':k,'version':1,'domain':'integer 0..100000','checks':101,'status':'experimental'})
 with DB.open('x',encoding='utf-8') as file:json.dump(rows,file,indent=2)
 print('Stored',len(rows),'identities; 303 development checks')
elif sys.argv[1]=='test':
 t0=time.perf_counter_ns();rows=json.loads(DB.read_text()); index={r['id']:r for r in rows if r['status']=='experimental' and r['version']==1 and r['domain']=='integer 0..100000'}; load_ns=time.perf_counter_ns()-t0
 def query(k,n):
  if k not in index or k not in OPS or type(n)!=int or not 0<=n<=100000:return None
  return OPS[k](n)
 r=random.Random(477);cases=[(k,n) for k in OPS for n in r.sample(range(101,10000),30)]
 a=time.perf_counter_ns();values=[query(k,n) for k,n in cases];reuse=time.perf_counter_ns()-a
 a=time.perf_counter_ns();expected=[direct(k,n) for k,n in cases];cold=time.perf_counter_ns()-a
 assert values==expected
 invalid=[('unknown',10),('sum_squares',-1),('sum_cubes',1.5),('sum_integers',100001)]
 assert all(query(k,n) is None for k,n in invalid)
 out={'fresh_correct':len(cases),'abstentions':len(invalid),'load_ms':load_ns/1e6,'reuse_ms':reuse/1e6,'cold_ms':cold/1e6,'library_bytes':DB.stat().st_size,'model_calls':0,'scope':'standalone predefined identities, not agent integration or learned discovery; no token comparison'}
 (P/'restart-results-v1.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
