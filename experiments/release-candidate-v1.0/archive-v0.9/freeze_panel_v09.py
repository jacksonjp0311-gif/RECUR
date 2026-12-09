import hashlib,json
from pathlib import Path
from fractions import Fraction as F
calls=[
('power-four-sum', 'recur_power_sum', {'power':'4','n':'173'}, {'status':'pass','value':str(sum(k**4 for k in range(1,174)))}, 'persisted reviewed power formula'),
('polynomial-identity', 'recur_polynomial', {'coefficients':['-1','0','1'],'x':'7/3'}, {'status':'pass','value':'40/9'}, 'pending candidate; requires approval'),
('rational-linear-solve','recur_linear_solve',{'matrix':[['2','1'],['1','1']],'rhs':['5/3','7/4']},{'status':'pass','value':['-1/12','11/6']},'pending candidate; requires approval'),
('sqrt-interval','recur_sqrt_bound',{'x':'225/49','lo':'15/7','hi':'15/7'},{'status':'pass','width':'0'},'deterministic exact checker'),
('descriptive-statistics','recur_statistics',{'values':['1/2','3/2','5/2']},{'status':'pass','value':{'count':'3','mean':'3/2','population_variance':'2/3','min':'1/2','max':'5/2'}},'deterministic exact calculator'),
('polynomial-derivative','recur_polynomial_derivative',{'coefficients':['1','2','3']},{'status':'pass','derivative':['2','6']},'pending candidate; requires approval'),
('rational-integral','recur_rational_integral',{'coefficients':['1','2','3'],'lower':'-1/2','upper':'3/2'},{'status':'pass','value':'15/2'},'pending candidate; requires approval'),
('probability-moments','recur_probability_moments',{'values':['0','1','2'],'weights':['1/6','1/2','1/3']},{'status':'pass','certificate':{'total_probability':'1','expectation':'7/6','second_moment':'11/6','variance':'17/36','minimum':'0','maximum':'2'}},'pending candidate; requires approval'),
('rational-interpolation','recur_rational_polynomial_interpolate',{'nodes':[['0','3'],['1','4'],['2','9'],['-1/2','4']]},{'status':'pass','coefficients':['3','-1','2']},'v0.8 admitted Lagrange procedure'),
]
inputs={'panel_id':'RECUR-V09-MIXED-9-TOOL','cases':[{'case_id':f'V09-{i:02d}','tool':tool,'arguments':args,'control_note':note} for i,(name,tool,args,exp,note) in enumerate(calls,1)]}
key={'panel_id':inputs['panel_id'],'cases':[{'case_id':f'V09-{i:02d}','expected':exp} for i,(name,tool,args,exp,note) in enumerate(calls,1)]}
canonical=json.dumps(inputs,sort_keys=True,separators=(',',':')).encode();inputs['sha256']=hashlib.sha256(canonical).hexdigest()
p=Path('experiments/release-candidate-v0.9');(p/'mixed-panel-inputs.json').write_text(json.dumps(inputs,indent=2)+'\n');(p/'private-mixed-panel-key.json').write_text(json.dumps(key,indent=2)+'\n')
print(json.dumps({'panel_id':inputs['panel_id'],'cases':len(calls),'sha256':inputs['sha256'],'key_separate':True}))
