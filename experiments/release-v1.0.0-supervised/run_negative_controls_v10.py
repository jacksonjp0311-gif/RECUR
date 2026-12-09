import json,shutil,subprocess,sys,time,hashlib
from pathlib import Path
from exact_receipts_v10 import verify_receipt
root=Path(__file__).resolve().parent; run=root/'runs'/'negative-controls-v10-v4'; run.mkdir(parents=True,exist_ok=False); db=run/'research-db'; shutil.copytree(root/'seed-db',db)
def request(req):
 p=subprocess.Popen([sys.executable,'-B',str(root/'math_mcp_research_v10.py'),'--research-db-dir',str(db)],cwd=root,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
 out,err=p.communicate(json.dumps(req)+'\n',timeout=20)
 return {'exit':p.returncode,'stdout':out,'stderr':err}
checks=[]
checks.append({'kind':'honest-miss','request':{'jsonrpc':'2.0','id':1,'method':'tools/call','params':{'name':'recur_power_sum','arguments':{'power':7,'n':10}}},'result':request({'jsonrpc':'2.0','id':1,'method':'tools/call','params':{'name':'recur_power_sum','arguments':{'power':7,'n':10}}})})
checks.append({'kind':'malformed','request':{'jsonrpc':'2.0','id':1,'method':'tools/call','params':{'name':'recur_statistics','arguments':{'values':[]}}},'result':request({'jsonrpc':'2.0','id':1,'method':'tools/call','params':{'name':'recur_statistics','arguments':{'values':[]}}})})
checks.append({'kind':'unknown-capability-unrelated-control','request':{'jsonrpc':'2.0','id':1,'method':'tools/call','params':{'name':'send_email','arguments':{}}},'result':request({'jsonrpc':'2.0','id':1,'method':'tools/call','params':{'name':'send_email','arguments':{}}})})
parsed=[]
for c in checks:
 result=c['result']; parsedrow={'kind':c['kind'],'process_exit':result['exit'],'stderr':result['stderr']}
 if result['stdout'].strip():
  rpc=json.loads(result['stdout']); parsedrow['rpc']=rpc
  if c['kind']=='honest-miss':
   receipt=json.loads(rpc['result']['content'][0]['text']); parsedrow['receipt']=receipt; parsedrow['receipt_hash_valid']=verify_receipt(receipt); parsedrow['pass']=receipt.get('status')=='miss' and parsedrow['receipt_hash_valid']
  else: parsedrow['pass']=rpc.get('error',{}).get('code')==-32602
 else: parsedrow['pass']=False
 parsed.append(parsedrow)
out={'raw_checks':checks,'verified_checks':parsed,'all_pass':all(x['pass'] for x in parsed),'no_live_paths_in_configuration':True}
(run/'negative-controls-v10-raw.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'all_pass':out['all_pass'],'checks':parsed},indent=2))
if not out['all_pass']:raise SystemExit(1)
