"""Isolated v0.9 RC: nine bounded mathematical query tools with canonical exact strings."""
import sys,hashlib,json,argparse
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'release-candidate-v0.7'))
from math_mcp_research_v07 import TOOLS
from reviewed_power_library import ReviewedPowerLibrary
from polynomial_library import PolynomialLibrary, normalize as normalize_polynomial
from inverse_library import InverseLibrary, normalized as normalize_matrix
from interval_certificate import sqrt_bound
from math_mcp_research import stats
from polynomial_calculus import PolynomialCalculusLibrary
from probability_moments import ProbabilityMomentsLibrary
from polynomial_interpolation import PolynomialInterpolationLibrary
from exact_receipts_v09 import receipt_v3, canonical_integer
from review_provenance_v09 import ReviewProvenance, digest

def versioned(row):
 return receipt_v3(row)

def serve(root):
 power=ReviewedPowerLibrary(root/'reviewed-power.db');poly=PolynomialLibrary(root/'poly.db');inv=InverseLibrary(root/'inverse.db')
 calc=PolynomialCalculusLibrary(root/'calculus.db');prob=ProbabilityMomentsLibrary(root/'probability.db');interp=PolynomialInterpolationLibrary(root/'interpolation.db')
 provenance=ReviewProvenance(root/'review-provenance.db')
 def polynomial_query(coefficients,x):
  row=poly.query(coefficients,x)
  if row.get('status')=='pass':row['revision']=provenance.active('recur_polynomial',digest(normalize_polynomial(coefficients)))
  return row
 def inverse_query(matrix,rhs):
  row=inv.query(matrix,rhs)
  if row.get('status')=='pass':row['revision']=provenance.active('recur_linear_solve',digest(normalize_matrix(matrix)))
  return row
 funcs={'recur_power_sum':lambda power,n:powerlib.query(power,n),
  'recur_polynomial':polynomial_query,
  'recur_linear_solve':inverse_query,
  'recur_sqrt_bound':sqrt_bound,'recur_statistics':stats,
  'recur_polynomial_derivative':lambda coefficients:calc.query_derivative(coefficients),
  'recur_rational_integral':lambda coefficients,lower,upper:calc.query_integral(coefficients,lower,upper),
  'recur_probability_moments':lambda values,weights:prob.query(values,weights),
  'recur_rational_polynomial_interpolate':lambda nodes:interp.query(nodes)}
 powerlib=power
 try:
  for line in sys.stdin:
   rid=None
   try:
    req=json.loads(line)
    if not isinstance(req,dict):raise ValueError('object required')
    if 'id' not in req:continue
    rid=req['id'];method=req.get('method')
    if method=='initialize':result={'protocolVersion':'2024-11-05','capabilities':{'tools':{}},'serverInfo':{'name':'RECUR math research v0.9','version':'0.9.0-rc1','receiptSchema':'recur.math.v3'}}
    elif method=='ping':result={}
    elif method=='tools/list':result={'tools':TOOLS}
    elif method=='tools/call':
     p=req['params'];name=p['name'];args=p['arguments'];spec=next((t for t in TOOLS if t['name']==name),None)
     if spec is None or not isinstance(args,dict) or set(args)!=set(spec['inputSchema']['required']):raise ValueError('unsupported query')
     args=dict(args)
     for key in ('power','n'):
      if key in args and isinstance(args[key],str):args[key]=int(canonical_integer(args[key]))
     result={'content':[{'type':'text','text':json.dumps(versioned(funcs[name](**args)))}]}
    else:raise ValueError('unsupported method')
    out={'jsonrpc':'2.0','id':rid,'result':result}
   except (ValueError,KeyError,TypeError,AttributeError,ArithmeticError):out={'jsonrpc':'2.0','id':rid,'error':{'code':-32602,'message':'Invalid or unsupported arithmetic query'}}
   print(json.dumps(out),flush=True)
 finally:
  for obj in (power,poly,inv,calc,prob,interp,provenance):obj.close()

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--research-db-dir',required=True,type=Path);a=p.parse_args()
 if not a.research_db_dir.is_dir():p.error('existing isolated DB directory required')
 serve(a.research_db_dir)

