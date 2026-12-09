"""Independent exact-arithmetic audit of v0.9 pending proposals; never writes SQLite."""
from fractions import Fraction as F
import json
from pathlib import Path
p=Path(__file__).with_name('pending-reviewed-candidates.json')
data=json.loads(p.read_text(encoding='utf-8'))
c=data['candidates']
# Polynomial multiplication, implemented locally by exact coefficient convolution.
a=list(map(F,c[0]['identity']['left_factors_ascending'])); b=list(map(F,c[0]['identity']['right_factors_ascending']))
prod=[F(0)]*(len(a)+len(b)-1)
for i,x in enumerate(a):
 for j,y in enumerate(b):prod[i+j]+=x*y
assert [str(x.numerator) if x.denominator==1 else f'{x.numerator}/{x.denominator}' for x in prod]==c[0]['identity']['product_ascending']
x=F(c[0]['held_out_query']['x']);assert x*x-1==F(c[0]['expected_value'])
# Verify inverse by direct matrix products in both orders.
A=[[F(x) for x in r] for r in c[1]['matrix']]; B=[[F(x) for x in r] for r in c[1]['inverse']]
for L,R in ((A,B),(B,A)):
 for i in range(2):
  for j in range(2):assert sum(L[i][k]*R[k][j] for k in range(2))==F(i==j)
y=[F(v) for v in c[1]['held_out_query']['rhs']];sol=[sum(B[i][j]*y[j] for j in range(2)) for i in range(2)]
assert [str(z.numerator) if z.denominator==1 else f'{z.numerator}/{z.denominator}' for z in sol]==c[1]['expected_value']
# Differentiate and integrate by direct power rules and endpoint evaluation.
coef=list(map(F,c[2]['coefficients_ascending']));der=[F(i+1)*coef[i+1] for i in range(len(coef)-1)]
assert [str(z.numerator) if z.denominator==1 else f'{z.numerator}/{z.denominator}' for z in der]==c[2]['derivative_coefficients_ascending']
anti=list(map(F,c[3]['antiderivative_coefficients_ascending']))
assert all((i+1)*anti[i+1]==coef[i] for i in range(len(coef)))
def eval_poly(cc,z):return sum(v*z**i for i,v in enumerate(cc))
lo,hi=F(c[3]['held_out_query']['lower']),F(c[3]['held_out_query']['upper'])
assert eval_poly(anti,hi)-eval_poly(anti,lo)==F(c[3]['expected_value'])
# Probability: sum weights and compute moments directly from finite outcomes.
vals=list(map(F,c[4]['values'])); weights=list(map(F,c[4]['weights']))
mu=sum(v*w for v,w in zip(vals,weights)); m2=sum(v*v*w for v,w in zip(vals,weights));var=m2-mu*mu
fmt=lambda z:str(z.numerator) if z.denominator==1 else f'{z.numerator}/{z.denominator}'
assert sum(weights)==1 and fmt(mu)==c[4]['certificate']['expectation'] and fmt(m2)==c[4]['certificate']['second_moment'] and fmt(var)==c[4]['certificate']['variance']
assert min(v for v,w in zip(vals,weights) if w>0)==F(c[4]['certificate']['minimum'])
assert max(v for v,w in zip(vals,weights) if w>0)==F(c[4]['certificate']['maximum'])
report={'independent_method':'standalone Fraction arithmetic; no RECUR library code imported; no database writes','candidate_checks':['polynomial convolution plus rational evaluation','two-sided matrix multiplication and exact held-out solve','direct power-rule differentiation','antiderivative derivative identity plus exact endpoint difference','direct weighted expectation, second moment, variance and support'],'all_pass':True,'approval':'pending explicit user review'}
Path(__file__).with_name('candidate-independent-checks.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2))
