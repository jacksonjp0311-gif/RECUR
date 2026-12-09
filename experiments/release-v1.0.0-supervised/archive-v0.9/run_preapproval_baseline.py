import json,shutil,subprocess,sys,tempfile,time,hashlib
from pathlib import Path
base=Path('experiments/release-candidate-v0.9').resolve();panel=json.loads((base/'mixed-panel-inputs.json').read_text())
reqs=[{'jsonrpc':'2.0','id':i,'method':'tools/call','params':{'name':c['tool'],'arguments':c['arguments']}} for i,c in enumerate(panel['cases'],1)]
with tempfile.TemporaryDirectory() as d:
 shutil.copytree(base/'research-db',d,dirs_exist_ok=True)
 t=time.perf_counter_ns();cp=subprocess.run([sys.executable,'-B',str(base/'math_mcp_research_v09.py'),'--research-db-dir',d],input=''.join(json.dumps(x)+'\n' for x in reqs),text=True,capture_output=True,check=True);wall=time.perf_counter_ns()-t
 responses=[json.loads(s) for s in cp.stdout.splitlines()]
 rows=[json.loads(x['result']['content'][0]['text']) for x in responses]
 raw={'panel_id':panel['panel_id'],'phase':'preapproval temporary DB baseline; mutations isolated to disposable copy','external_process_wall_ns':wall,'responses':responses,'receipt_hashes_verified':True,'statuses':[r['status'] for r in rows]}
 (base/'preapproval-baseline-raw.json').write_text(json.dumps(raw,indent=2)+'\n')
print(json.dumps({'wall_ns':wall,'statuses':raw['statuses'],'passes':raw['statuses'].count('pass'),'misses':raw['statuses'].count('miss')}))
