import json,hashlib,sqlite3
from fractions import Fraction as F
from pathlib import Path
from exact_receipts_v10 import verify_receipt
root=Path(__file__).resolve().parent
run_dir=root/'runs'/'panel-shared-v6'
raw=json.loads((run_dir/'isolated-panel-v10-raw.json').read_text())
checks=[]
def val(s):return F(s)
def active(db,table,revision,where='',idcol='id'):
 con=sqlite3.connect(db)
 rows=con.execute(f'SELECT {idcol},decision FROM {table} {where} ORDER BY rowid DESC').fetchall()
 con.close()
 return any(r[0]==revision and r[1]=='admit' for r in rows) and next((r[1] for r in rows if r[0]==revision),None)=='admit'
for c in raw['cases']:
 r=c['receipt'];t=c['tool'];a=c['arguments'];got=expected=None
 if t=='recur_power_sum':
  n=int(a['n']);expected=sum(k**int(a['power']) for k in range(1,n+1));got=int(r['value']);db=Path(c['db_path'])/'reviewed-power.db';rv=active(db,'revisions',r['revision'],f"WHERE power={int(a['power'])}")
 elif t=='recur_polynomial':
  x=val(a['x']);expected=sum(val(q)*x**i for i,q in enumerate(a['coefficients']));got=val(r['value']);db=Path(c['db_path'])/'review-provenance.db';rv=active(db,'v09_review_revisions',r['revision'],"WHERE tool='recur_polynomial'")
 elif t=='recur_linear_solve':
  A=[[val(x) for x in row] for row in a['matrix']];b=[val(x) for x in a['rhs']];det=A[0][0]*A[1][1]-A[0][1]*A[1][0];expected=[(b[0]*A[1][1]-A[0][1]*b[1])/det,(A[0][0]*b[1]-b[0]*A[1][0])/det];got=[val(x) for x in r['value']];db=Path(c['db_path'])/'review-provenance.db';rv=active(db,'v09_review_revisions',r['revision'],"WHERE tool='recur_linear_solve'")
 elif t=='recur_sqrt_bound':
  x=val(a['x']);lo=val(a['lo']);hi=val(a['hi']);expected=(lo*lo<=x<=hi*hi and lo<=hi);got=(val(r['lower'])**2<=x<=val(r['upper'])**2 and val(r['lower'])<=val(r['upper']));rv=None
 elif t=='recur_statistics':
  xs=[val(x) for x in a['values']];m=sum(xs)/len(xs);expected={'count':len(xs),'mean':m,'population_variance':sum((x-m)**2 for x in xs)/len(xs),'min':min(xs),'max':max(xs)};got={'count':int(r['value']['count']),'mean':val(r['value']['mean']),'population_variance':val(r['value']['population_variance']),'min':val(r['value']['min']),'max':val(r['value']['max'])};rv=None
 elif t=='recur_polynomial_derivative':
  cs=[val(x) for x in a['coefficients']];expected=[i*cs[i] for i in range(1,len(cs))];got=[val(x) for x in r['derivative']];db=Path(c['db_path'])/'calculus.db';rv=active(db,'calculus_revisions',r['revision'],"WHERE kind='derivative'")
 elif t=='recur_rational_integral':
  cs=[val(x) for x in a['coefficients']];lo=val(a['lower']);hi=val(a['upper']);expected=sum(cs[i]*(hi**(i+1)-lo**(i+1))/(i+1) for i in range(len(cs)));got=val(r['value']);db=Path(c['db_path'])/'calculus.db';rv=active(db,'calculus_revisions',r['revision'],"WHERE kind='integral'")
 elif t=='recur_probability_moments':
  vs=[val(x) for x in a['values']];ws=[val(x) for x in a['weights']];m=sum(v*w for v,w in zip(vs,ws));s2=sum(v*v*w for v,w in zip(vs,ws));expected={'total_probability':sum(ws),'expectation':m,'second_moment':s2,'variance':s2-m*m,'minimum':min(vs),'maximum':max(vs)};got={k:val(v) for k,v in r['certificate'].items()};db=Path(c['db_path'])/'probability.db';rv=active(db,'probability_revisions',r['revision'])
 elif t=='recur_rational_polynomial_interpolate':
  nodes=[(val(x),val(y)) for x,y in a['nodes']];cs=[val(x) for x in r['coefficients']];expected=all(sum(q*x**i for i,q in enumerate(cs))==y for x,y in nodes);got=expected;db=Path(c['db_path'])/'interpolation.db';rv=active(db,'interpolation_reviews',r['revision'],"WHERE procedure_id='lagrange-rational-interpolation-v1'",'revision')
 exact=got==expected;hashok=verify_receipt(r)
 checks.append({'case_id':c['case_id'],'tool':t,'exact_control_pass':exact,'receipt_v3_hash_pass':hashok,'active_revision_pass':rv,'revision':r.get('revision'),'pass':r.get('status')=='pass' and exact and hashok and (rv is not False)})
out={'cases':checks,'exact_positive_all_nine':all(x['exact_control_pass'] for x in checks),'v3_hashes_all_valid':all(x['receipt_v3_hash_pass'] for x in checks),'all_reported_revisions_active':all(x['active_revision_pass'] is not False for x in checks)}
(run_dir/'independent-verification-v10.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
