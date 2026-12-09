import json,subprocess,sys,time
from pathlib import Path
base=Path(__file__).resolve().parent;panel=json.loads((base/'mixed-panel-inputs.json').read_text())
req=[{'jsonrpc':'2.0','id':i,'method':'tools/call','params':{'name':c['tool'],'arguments':c['arguments']}} for i,c in enumerate(panel['cases'],1)]
start=time.perf_counter_ns();cp=subprocess.run([sys.executable,'-B',str(base/'math_mcp_research_v09.py'),'--research-db-dir',str(base/'research-db')],input=''.join(json.dumps(x)+'\n' for x in req),capture_output=True,text=True,check=True);wall=time.perf_counter_ns()-start
rows=[json.loads(x['result']['content'][0]['text']) for x in (json.loads(s) for s in cp.stdout.splitlines())]
(base/'fresh-process-persistence-raw.json').write_text(json.dumps({'process':'second new MCP subprocess, after prior panel process ended','external_wall_ns':wall,'rows':rows},indent=2)+'\n')
print(json.dumps({'fresh_process_wall_ns':wall,'statuses':[r['status'] for r in rows],'all_revisions_present':sum(bool(r.get('revision')) for r in rows)}))
