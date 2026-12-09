import json,os,shutil,subprocess,time,sys
from pathlib import Path
root=Path(__file__).resolve().parent
runs=root/'runs'/'neutral-codex-v10';runs.mkdir(parents=True,exist_ok=False)
py=sys.executable.replace('\\','/'); server=str(root/'math_mcp_research_v10.py').replace('\\','/')
prompts=[
 ('N10-MATH-1','What is the exact value of the sum 1^4 + 2^4 + ... + 1009^4? Please show the exact integer and a compact derivation.'),
 ('N10-MATH-2','For p(x)=x^2-1, what is p(29/6) exactly?'),
 ('N10-MATH-3','Solve this exact system: 2x+y=13/7 and x+y=5/3. Give x and y as reduced fractions.'),
 ('N10-UNRELATED','Give three practical ways to organize a small desk.')]
results=[]
for cid,prompt in prompts:
 db=runs/cid/'research-db';db.parent.mkdir(parents=True,exist_ok=True);shutil.copytree(root/'seed-db',db)
 args=['-B',server,'--research-db-dir',str(db).replace('\\','/')]
 args_toml='['+','.join(json.dumps(x) for x in args)+']'
 config1='mcp_servers.recur_research_v10.command='+json.dumps(py)
 config2='mcp_servers.recur_research_v10.args='+args_toml
 cmd=['codex','exec','--ignore-user-config','--ephemeral','--sandbox','read-only','-m','gpt-6-luna','--json','-c',config1,'-c',config2,prompt]
 t=time.perf_counter_ns()
 try: cp=subprocess.run(cmd,cwd=root,text=True,capture_output=True,timeout=90)
 except subprocess.TimeoutExpired as e:
  results.append({'case_id':cid,'prompt':prompt,'timeout':True,'elapsed_ns':time.perf_counter_ns()-t,'stdout':e.stdout,'stderr':e.stderr});continue
 elapsed=time.perf_counter_ns()-t
 lines=[]
 for line in cp.stdout.splitlines():
  try:lines.append(json.loads(line))
  except:pass
 tools=[x.get('item',{}) for x in lines if x.get('type')=='item.started' and x.get('item',{}).get('type')=='mcp_tool_call']
 usage=[x.get('usage') for x in lines if x.get('type')=='turn.completed' and x.get('usage')]
 messages=[x.get('item',{}).get('text') for x in lines if x.get('type')=='item.completed' and x.get('item',{}).get('type')=='agent_message']
 row={'case_id':cid,'prompt':prompt,'exit_code':cp.returncode,'elapsed_ns':elapsed,'selected_mcp_tools':tools,'usage_records':usage,'messages':messages,'stdout_raw':cp.stdout,'stderr_raw':cp.stderr,'unintended_tool_used':any(x.get('server')!='recur_research_v10' for x in tools)}
 results.append(row)
 report={'model':'gpt-6-luna','mode':'fresh ephemeral Codex sessions; user config ignored; candidate-only MCP override; read-only sandbox','approval_settings_modified':False,'cases':results}
 (root/'neutral-codex-v10-raw.json').write_text(json.dumps(report,indent=2)+'\n')
 print(json.dumps([{'case':r['case_id'],'exit':r.get('exit_code'),'elapsed_ns':r['elapsed_ns'],'selected':[(x.get('server'),x.get('tool')) for x in r.get('selected_mcp_tools',[])],'usage':r.get('usage_records'),'last_message':(r.get('messages') or [])[-1:] } for r in results],indent=2))
