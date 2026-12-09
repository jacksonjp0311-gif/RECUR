import json,subprocess,sys,time
from pathlib import Path
base=Path(__file__).resolve().parent
panel=json.loads((base/'mixed-panel-inputs.json').read_text(encoding='utf-8'))
req=[{'jsonrpc':'2.0','id':i,'method':'tools/call','params':{'name':c['tool'],'arguments':c['arguments']}} for i,c in enumerate(panel['cases'],1)]
start=time.perf_counter_ns();cp=subprocess.run([sys.executable,'-B',str(base/'math_mcp_research_v09.py'),'--research-db-dir',str(base/'research-db')],input=''.join(json.dumps(x)+'\n' for x in req),capture_output=True,text=True,check=True);elapsed=time.perf_counter_ns()-start
rows=[json.loads(s) for s in cp.stdout.splitlines()]
raw={'panel_id':panel['panel_id'],'panel_sha256':panel['sha256'],'process':'new MCP subprocess started after five candidate admissions','external_submission_to_completed_response_ns':elapsed,'requests':req,'responses':rows,'stderr':cp.stderr,'token_usage':'unavailable'}
(base/'mixed-panel-restart-raw.json').write_text(json.dumps(raw,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'process_wall_ns':elapsed,'responses':len(rows),'statuses':[json.loads(r['result']['content'][0]['text'])['status'] for r in rows]}))
