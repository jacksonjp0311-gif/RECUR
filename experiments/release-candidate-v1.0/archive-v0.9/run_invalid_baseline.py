import json,shutil,subprocess,sys,tempfile,time
from pathlib import Path
base=Path('experiments/release-candidate-v0.9').resolve(); calls=[
('recur_power_sum',{'power':'4','n':'1000001'}),
('recur_polynomial',{'coefficients':['bad'],'x':'0'}),
('recur_linear_solve',{'matrix':[['1','2'],['3']],'rhs':['1','2']}),
('recur_sqrt_bound',{'x':'NaN','lo':'0','hi':'1'}),
('recur_statistics',{'values':[]}),
('recur_polynomial_derivative',{'coefficients':[]}),
('recur_rational_integral',{'coefficients':['1'],'lower':'bad','upper':'1'}),
('recur_probability_moments',{'values':['0','1'],'weights':['1/2','1/4']}),
('recur_rational_polynomial_interpolate',{'nodes':[['0','1'],['0','2']]})]
req=[{'jsonrpc':'2.0','id':i,'method':'tools/call','params':{'name':n,'arguments':a}} for i,(n,a) in enumerate(calls,1)]
req += [{'jsonrpc':'2.0','id':10,'method':'tools/call','params':{'name':'recur_unrelated','arguments':{'query':'gardening'}}}]
with tempfile.TemporaryDirectory() as d:
 shutil.copytree(base/'research-db',d,dirs_exist_ok=True)
 cp=subprocess.run([sys.executable,'-B',str(base/'math_mcp_research_v09.py'),'--research-db-dir',d],input=''.join(json.dumps(x)+'\n' for x in req),text=True,capture_output=True,check=True)
 rows=[json.loads(s) for s in cp.stdout.splitlines()]
 raw={'cases':[{'id':i+1,'tool':calls[i][0],'response':rows[i]} for i in range(9)],'unrelated_unknown_tool_response':rows[9],'all_invalid_calls_rejected':all('error' in x and x['error']['code']==-32602 for x in rows),'temporary_database':'disposable clone; original candidate DB not written'}
 assert raw['all_invalid_calls_rejected']
 Path(base/'malformed-and-unknown-raw.json').write_text(json.dumps(raw,indent=2)+'\n')
 print(json.dumps({'malformed_calls':9,'rejected':raw['all_invalid_calls_rejected'],'unknown_tool_rejected':rows[9]['error']['code']==-32602}))
