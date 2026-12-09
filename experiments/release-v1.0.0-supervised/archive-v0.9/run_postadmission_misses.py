import json,shutil,subprocess,sys,tempfile
from pathlib import Path
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base))
from exact_receipts_v09 import verify_receipt
misses=[
('power-six','recur_power_sum',{'power':'6','n':'10'}),
('polynomial-unapproved-identity','recur_polynomial',{'coefficients':['1','0','1'],'x':'0'}),
('inverse-unapproved-matrix','recur_linear_solve',{'matrix':[['1','0'],['0','1']],'rhs':['3','4']}),
('derivative-unreviewed-coefficients','recur_polynomial_derivative',{'coefficients':['0','0','1']}),
('integral-unreviewed-coefficients','recur_rational_integral',{'coefficients':['0','0','1'],'lower':'0','upper':'1'}),
('probability-unreviewed-distribution','recur_probability_moments',{'values':['1','2'],'weights':['1/2','1/2']})]
req=[{'jsonrpc':'2.0','id':i,'method':'tools/call','params':{'name':tool,'arguments':args}} for i,(_,tool,args) in enumerate(misses,1)]
with tempfile.TemporaryDirectory() as d:
 shutil.copytree(base/'research-db',d,dirs_exist_ok=True)
 cp=subprocess.run([sys.executable,'-B',str(base/'math_mcp_research_v09.py'),'--research-db-dir',d],input=''.join(json.dumps(x)+'\n' for x in req),capture_output=True,text=True,check=True)
 rows=[json.loads(x['result']['content'][0]['text']) for x in map(json.loads,cp.stdout.splitlines())]
assert all(r['status']=='miss' and verify_receipt(r) for r in rows)
# The general interpolation procedure is demonstrated to miss only in a clean, separate fixture DB.
with tempfile.TemporaryDirectory() as d:
 q={'jsonrpc':'2.0','id':99,'method':'tools/call','params':{'name':'recur_rational_polynomial_interpolate','arguments':{'nodes':[['0','1'],['1','2']]}}}
 cp=subprocess.run([sys.executable,'-B',str(base/'math_mcp_research_v09.py'),'--research-db-dir',d],input=json.dumps(q)+'\n',capture_output=True,text=True,check=True)
 interp=json.loads(json.loads(cp.stdout)['result']['content'][0]['text']);assert interp['status']=='miss' and verify_receipt(interp)
(base/'postadmission-misses-raw.json').write_text(json.dumps({'scope':'all misses run in disposable DB clones; clean isolated fixture used for interpolation miss','calls':req,'receipts':rows,'interpolation_clean_fixture_receipt':interp,'all_receipt_hashes_valid':True,'all_expected_misses':True},indent=2)+'\n')
print(json.dumps({'postadmission_honest_misses':len(rows)+1,'all_miss':True,'persistent_candidate_db_modified':False}))
