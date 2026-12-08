import pathlib,os,json,random,subprocess,time,statistics
p=pathlib.Path(__file__).parent; exe=pathlib.Path(os.environ['LOCALAPPDATA'])/'Perci/app/bin/perci.exe'; env=dict(os.environ); env.pop('PERCI_RUN_ID',None)
r=random.Random(912); ns=r.sample(range(1000,5000),12); queries=ns*2;r.shuffle(queries)
def call(n):
 v=n*(n+1)*(2*n+1)//6
 proc=subprocess.run([str(exe),'tool','exact'],input=json.dumps({'expr':f'{n}*{n+1}*{2*n+1}/6','claimed':str(v)}),text=True,capture_output=True,env=env,check=True,timeout=15)
 row=json.loads(proc.stdout);assert row['status']=='pass' and int(row['result']['value'])==sum(k*k for k in range(1,n+1));return {'n':n,'value':v,'receipt':row['receipt']['receipt_sha256'],'elapsed_us':row['receipt']['elapsed_us']}
start=time.perf_counter(); receipts=[call(n) for n in ns]; elapsed=time.perf_counter()-start
report={'fresh_perci_checks':len(receipts),'exact_matches':len(receipts),'wall_seconds':elapsed,'median_engine_us':statistics.median(x['elapsed_us'] for x in receipts),'receipts':receipts,'scope':'arithmetic CLI integration only, no model calls, no live policy changes; no token savings measured'}
(p/'perci-exact-results.json').write_text(json.dumps(report,indent=2));print({k:v for k,v in report.items() if k!='receipts'})
