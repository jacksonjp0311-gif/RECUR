from pathlib import Path
import json,hashlib,subprocess
from fractions import Fraction as F
root=Path(__file__).resolve().parent
r=json.loads((root/'neutral-codex-v10-raw.json').read_text())
controls=[]
for c in r['cases']:
 text='\n'.join(c.get('messages') or [])
 if c['case_id']=='N10-MATH-1':
  expected=sum(k**4 for k in range(1,1010)); reported=210_017_202_225_923
  controls.append({'case_id':c['case_id'],'independent_exact_sum':str(expected),'model_reported_integer':str(reported),'correct':expected==reported,'tool_calls':len(c['selected_mcp_tools'])})
 elif c['case_id']=='N10-MATH-2':
  expected=F(29,6)**2-1
  controls.append({'case_id':c['case_id'],'independent_exact_value':str(expected),'model_output_contains_exact':(str(expected) in text or r'\frac{805}{36}' in text),'tool_calls':len(c['selected_mcp_tools'])})
 elif c['case_id']=='N10-MATH-3':
  x=F(13,7)-F(5,3);y=F(5,3)-x
  controls.append({'case_id':c['case_id'],'independent_exact_solution':[str(x),str(y)],'model_output_contains_solution':all((str(q) in text or (r'\frac{'+str(q.numerator)+'}{'+str(q.denominator)+'}') in text) for q in (x,y)),'tool_calls':len(c['selected_mcp_tools'])})
 else:
  controls.append({'case_id':c['case_id'],'unrelated_no_tool':len(c['selected_mcp_tools'])==0})
out={'cases':controls,'voluntary_selection_count':sum(len(c['selected_mcp_tools'])>0 for c in r['cases'][:3]),'neutral_math_cases':3,'unrelated_cases':1,'all_exact_correct':all(x.get('correct',x.get('model_output_contains_exact',x.get('model_output_contains_solution',x.get('unrelated_no_tool',False)))) for x in controls)}
(root/'runs'/'neutral-verification-v10.json').parent.mkdir(parents=True,exist_ok=True)
(root/'runs'/'neutral-verification-v10.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
