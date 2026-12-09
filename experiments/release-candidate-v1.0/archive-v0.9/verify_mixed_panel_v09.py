"""Independent exact panel checks and active-revision/receipt verification."""
from fractions import Fraction as F
from pathlib import Path
import hashlib,json,sqlite3
from exact_receipts_v09 import verify_receipt
base=Path(__file__).resolve().parent;raw=json.loads((base/'mixed-panel-restart-raw.json').read_text());panel=json.loads((base/'mixed-panel-inputs.json').read_text());key=json.loads((base/'private-mixed-panel-key.json').read_text());db=base/'research-db'
panel_body={k:v for k,v in panel.items() if k!='sha256'}
assert hashlib.sha256(json.dumps(panel_body,sort_keys=True,separators=(',',':')).encode()).hexdigest()==panel['sha256']
assert raw['panel_sha256']==panel['sha256'] and len(raw['responses'])==9
rows=[json.loads(x['result']['content'][0]['text']) for x in raw['responses']]
assert all(r['status']=='pass' and r['schema']=='recur.math.v3' and r['version']=='0.9.0-rc1' and verify_receipt(r) for r in rows)
# Exact expected controls are rederived here using only Fraction and elementary identities.
checks=[]
n=173;checks.append(int(rows[0]['value'])==sum(k**4 for k in range(1,n+1)))
x=F(7,3);checks.append(F(rows[1]['value'])==x*x-1)
A=[[F(2),F(1)],[F(1),F(1)]];b=[F(5,3),F(7,4)];det=A[0][0]*A[1][1]-A[0][1]*A[1][0];sol=[(A[1][1]*b[0]-A[0][1]*b[1])/det,(-A[1][0]*b[0]+A[0][0]*b[1])/det];checks.append(list(map(F,rows[2]['value']))==sol)
checks.append(F(rows[3]['lower'])**2<=F(rows[3]['x'])<=F(rows[3]['upper'])**2 and F(rows[3]['width'])==F(0))
vals=[F(1,2),F(3,2),F(5,2)];mu=sum(vals)/len(vals);var=sum((v-mu)**2 for v in vals)/len(vals);sv=rows[4]['value'];checks.append(int(sv['count'])==len(vals) and F(sv['mean'])==mu and F(sv['population_variance'])==var and F(sv['min'])==min(vals) and F(sv['max'])==max(vals))
coeff=[F(1),F(2),F(3)];der=[F(i+1)*coeff[i+1] for i in range(len(coeff)-1)];checks.append(list(map(F,rows[5]['derivative']))==der)
def ev(c,z):return sum(a*z**i for i,a in enumerate(c))
anti=[F(0),F(1),F(1),F(1)];checks.append(F(rows[6]['value'])==ev(anti,F(3,2))-ev(anti,F(-1,2)))
pv=[F(0),F(1),F(2)];pw=[F(1,6),F(1,2),F(1,3)];em=sum(x*y for x,y in zip(pv,pw));e2=sum(x*x*y for x,y in zip(pv,pw));cert=rows[7]['certificate'];checks.append(sum(pw)==1 and F(cert['expectation'])==em and F(cert['second_moment'])==e2 and F(cert['variance'])==e2-em*em and F(cert['minimum'])==min(pv) and F(cert['maximum'])==max(pv))
# Independent Vandermonde Gaussian elimination for interpolation coefficients.
nodes=[(F(x),F(y)) for x,y in panel['cases'][8]['arguments']['nodes']];M=[[x**j for j in range(len(nodes))]+[y] for x,y in nodes]
for col in range(len(nodes)):
 pivot=next(i for i in range(col,len(nodes)) if M[i][col]);M[col],M[pivot]=M[pivot],M[col];q=M[col][col];M[col]=[v/q for v in M[col]]
 for i in range(len(nodes)):
  if i!=col:
   q=M[i][col];M[i]=[u-q*v for u,v in zip(M[i],M[col])]
coeff=[M[i][-1] for i in range(len(nodes))]
while len(coeff)>1 and coeff[-1]==0:coeff.pop()
checks.append(list(map(F,rows[8]['coefficients']))==coeff and all(ev(coeff,x)==y for x,y in nodes))
assert all(checks), checks
# Active revision provenance is checked against the isolated SQLite revision stores.
def latest(sql,params=()):
 con=sqlite3.connect(db/sql[0])
 try:return con.execute(sql[1],params).fetchone()
 finally:con.close()
expected={
0:latest(('reviewed-power.db',"SELECT id FROM revisions WHERE power=4 AND decision='admit' ORDER BY rowid DESC LIMIT 1"))[0],
1:latest(('review-provenance.db',"SELECT id FROM v09_review_revisions WHERE tool='recur_polynomial' AND decision='admit' ORDER BY rowid DESC LIMIT 1"))[0],
2:latest(('review-provenance.db',"SELECT id FROM v09_review_revisions WHERE tool='recur_linear_solve' AND decision='admit' ORDER BY rowid DESC LIMIT 1"))[0],
5:latest(('calculus.db',"SELECT id FROM calculus_revisions WHERE kind='derivative' AND decision='admit' ORDER BY rowid DESC LIMIT 1"))[0],
6:latest(('calculus.db',"SELECT id FROM calculus_revisions WHERE kind='integral' AND decision='admit' ORDER BY rowid DESC LIMIT 1"))[0],
7:latest(('probability.db',"SELECT id FROM probability_revisions WHERE decision='admit' ORDER BY rowid DESC LIMIT 1"))[0],
8:latest(('interpolation.db',"SELECT revision FROM interpolation_reviews WHERE decision='admit' ORDER BY rowid DESC LIMIT 1"))[0]}
for i,rev in expected.items():assert rows[i]['revision']==rev,(i,rows[i].get('revision'),rev)
# Check all admission receipts: original v2 bytes and v3 exposed form.
adm=json.loads((base/'five-candidate-admission-receipts.json').read_text());admission_ok=True
for ent in adm['receipts']:
 admission_ok &= verify_receipt(ent['library_receipt_v2']) and verify_receipt(ent['library_receipt_v3'])
 if 'provenance_revision' in ent:
  pr=ent['provenance_revision'];body={k:v for k,v in pr.items() if k not in ('schema','revision')};admission_ok &= hashlib.sha256(json.dumps(body,sort_keys=True,separators=(',',':')).encode()).hexdigest()==pr['revision']
assert admission_ok
second=json.loads((base/'fresh-process-persistence-raw.json').read_text());rows2=second['rows']
assert len(rows2)==9 and all(r['status']=='pass' and verify_receipt(r) for r in rows2)
for i,(r1,r2) in enumerate(zip(rows,rows2)):
 for field in ('operation','status','value','coefficients','derivative','certificate','revision'):
  if field in r1:assert r1[field]==r2[field],(i,field)
for i,rev in expected.items():assert rows2[i]['revision']==rev
internal={r['operation']:r.get('elapsed_ns','not supplied') for r in rows}
report={'panel_id':panel['panel_id'],'panel_sha256':panel['sha256'],'valid_cases':len(rows),'exact_independent_controls_passed':sum(checks),'receipt_v3_hashes_valid':sum(verify_receipt(r) for r in rows),'active_revisions_matching':len(expected),'admission_receipts_verified':len(adm['receipts']),'admission_receipt_hashes_valid':bool(admission_ok),'external_submission_to_completed_response_ns':raw['external_submission_to_completed_response_ns'],'internal_receipt_elapsed_ns_by_operation':internal,'fresh_process_repeat':{'cases':len(rows2),'receipts_valid':sum(verify_receipt(r) for r in rows2),'exact_results_equal':True,'active_revisions_matching':len(expected),'external_wall_ns':second['external_wall_ns']},'tokens':'unavailable','verdict':'PASS'}
(base/'mixed-panel-verification-v09.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
