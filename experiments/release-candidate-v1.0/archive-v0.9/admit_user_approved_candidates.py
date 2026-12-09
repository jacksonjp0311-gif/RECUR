"""Perform only the five user-approved admissions in the isolated v0.9 DB."""
import json,subprocess,sys
from pathlib import Path
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
if (HERE/'five-candidate-admission-receipts.json').exists():
 raise SystemExit('Admission receipts already exist; refusing to replay reviewed admissions.')
# Re-run independent Fraction-based proof audit before any database writes.
cp=subprocess.run([sys.executable,'-B',str(HERE/'independent_candidate_checks.py')],capture_output=True,text=True,check=True,cwd=ROOT)
proof=json.loads(cp.stdout);assert proof['all_pass']
p=json.loads((HERE/'pending-reviewed-candidates.json').read_text(encoding='utf-8'));C=p['candidates'];db=HERE/'research-db'
sys.path.insert(0,str(ROOT));sys.path.insert(0,str(HERE))
from polynomial_library import PolynomialLibrary,normalize
from inverse_library import InverseLibrary,normalized
from polynomial_calculus import PolynomialCalculusLibrary,derivative_certificate,antiderivative_certificate
from probability_moments import ProbabilityMomentsLibrary,moment_certificate
from review_provenance_v09 import ReviewProvenance,digest
from exact_receipts_v09 import receipt_v3
src='Explicit user approval in Codex session on 2026-12-08; isolated RECUR v0.9 research database only.'
poly=PolynomialLibrary(db/'poly.db');inv=InverseLibrary(db/'inverse.db');calc=PolynomialCalculusLibrary(db/'calculus.db');prob=ProbabilityMomentsLibrary(db/'probability.db');prov=ReviewProvenance(db/'review-provenance.db')
receipts=[]
try:
 c=C[0];r=poly.admit(c['identity']['left_factors_ascending'],c['identity']['right_factors_ascending'],c['identity']['product_ascending']);assert r['status']=='pass'
 key=digest(normalize(c['identity']['product_ascending']));pr=prov.record(c['tool'],key,c['identity'],src)
 receipts.append({'candidate_id':c['candidate_id'],'library_receipt_v2':r,'library_receipt_v3':receipt_v3(r),'provenance_revision':pr})
 c=C[1];r=inv.admit(c['matrix'],c['inverse']);assert r['status']=='pass'
 key=digest(normalized(c['matrix']));pr=prov.record(c['tool'],key,{'matrix':c['matrix'],'inverse':c['inverse']},src)
 receipts.append({'candidate_id':c['candidate_id'],'library_receipt_v2':r,'library_receipt_v3':receipt_v3(r),'provenance_revision':pr})
 c=C[2];cert=derivative_certificate(c['coefficients_ascending']);assert cert==c['derivative_coefficients_ascending']
 r=calc.review('derivative',c['coefficients_ascending'],cert,src,'admit');assert r['status']=='pass'
 receipts.append({'candidate_id':c['candidate_id'],'library_receipt_v2':r,'library_receipt_v3':receipt_v3(r)})
 c=C[3];cert=antiderivative_certificate(c['coefficients_ascending']);assert cert==c['antiderivative_coefficients_ascending']
 r=calc.review('integral',c['coefficients_ascending'],cert,src,'admit');assert r['status']=='pass'
 receipts.append({'candidate_id':c['candidate_id'],'library_receipt_v2':r,'library_receipt_v3':receipt_v3(r)})
 c=C[4];cert=moment_certificate(c['values'],c['weights']);assert cert==c['certificate']
 r=prob.review(c['values'],c['weights'],cert,src,'admit');assert r['status']=='pass'
 receipts.append({'candidate_id':c['candidate_id'],'library_receipt_v2':r,'library_receipt_v3':receipt_v3(r)})
finally:
 for x in (poly,inv,calc,prob,prov):x.close()
out={'approval':'Explicit user approval: five candidates in pending-reviewed-candidates.json; isolated v0.9 DB only.','independent_recheck':proof,'source':src,'receipts':receipts}
(HERE/'five-candidate-admission-receipts.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'admitted':len(receipts),'receipt_schemas':['recur.math.v3']*len(receipts),'ids':[x['candidate_id'] for x in receipts]}))
