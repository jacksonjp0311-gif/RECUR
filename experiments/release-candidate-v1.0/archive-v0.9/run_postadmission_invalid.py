import json,shutil,subprocess,sys,tempfile
from pathlib import Path
base=Path(__file__).resolve().parent
calls=[
('recur_power_sum',{'power':'4','n':'1000001'}),('recur_polynomial',{'coefficients':['bad'],'x':'0'}),('recur_linear_solve',{'matrix':[['1','2'],['3']],'rhs':['1','2']}),('recur_sqrt_bound',{'x':'NaN','lo':'0','hi':'1'}),('recur_statistics',{'values':[]}),('recur_polynomial_derivative',{'coefficients':[]}),('recur_rational_integral',{'coefficients':['1'],'lower':'bad','upper':'1'}),('recur_probability_moments',{'values':['0','1'],'weights':['1/2','1/4']}),('recur_rational_polynomial_interpolate',{'nodes':[['0','1'],['0','2']]})]
req=[{'jsonrpc':'2.0','id':i,'method':'tools/call','params':{'name':n,'arguments':a}} for i,(n,a) in enumerate(calls,1)];req.append({'jsonrpc':'2.0','id':10,'method':'tools/call','params':{'name':'recur_non_math','arguments':{'prompt':'plants'}}})
with tempfile.TemporaryDirectory() as d:
 shutil.copytree(base/'research-db',d,dirs_exist_ok=True);cp=subprocess.run([sys.executable,'-B',str(base/'math_mcp_research_v09.py'),'--research-db-dir',d],input=''.join(json.dumps(x)+'\n' for x in req),capture_output=True,text=True,check=True);rows=[json.loads(x) for x in cp.stdout.splitlines()]
assert len(rows)==10 and all('error' in x and x['error']['code']==-32602 for x in rows)
(base/'postadmission-invalid-raw.json').write_text(json.dumps({'scope':'disposable isolated DB copy','requests':req,'responses':rows,'all_rejected':True},indent=2)+'\n')
print(json.dumps({'malformed_calls':9,'unknown_tool_rejected':True,'pass':True}))
