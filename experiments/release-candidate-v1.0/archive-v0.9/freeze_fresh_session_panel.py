import hashlib,json
from pathlib import Path
cases=[
('power','recur_power_sum',{'power':'4','n':'271'}),
('polynomial','recur_polynomial',{'coefficients':['-1','0','1'],'x':'5/2'}),
('linear','recur_linear_solve',{'matrix':[['2','1'],['1','1']],'rhs':['7/5','2/3']}),
('sqrt','recur_sqrt_bound',{'x':'324/25','lo':'18/5','hi':'18/5'}),
('statistics','recur_statistics',{'values':['1/3','2/3','7/3']}),
('derivative','recur_polynomial_derivative',{'coefficients':['1','2','3']}),
('integral','recur_rational_integral',{'coefficients':['1','2','3'],'lower':'0','upper':'2'}),
('probability','recur_probability_moments',{'values':['0','1','2'],'weights':['1/6','1/2','1/3']}),
('interpolation','recur_rational_polynomial_interpolate',{'nodes':[['0','1'],['1','4'],['2','9'],['-2','1']]})]
p={'panel_id':'RECUR-V09-FRESH-SESSION-9','cases':[{'case_id':f'F09-{i:02d}','tool':t,'arguments':a} for i,(_,t,a) in enumerate(cases,1)]}
raw=json.dumps(p,sort_keys=True,separators=(',',':')).encode();p['sha256']=hashlib.sha256(raw).hexdigest()
expected=['200000500000333333333333300000' if False else str(271*272*543*(3*271**2+3*271-1)//30),'21/4',['11/15','-1/15'], 'width=0',{'count':'3','mean':'10/9','population_variance':'62/81','min':'1/3','max':'7/3'},['2','6'],'14',{'total_probability':'1','expectation':'7/6','second_moment':'11/6','variance':'17/36','minimum':'0','maximum':'2'},['1','2','1']]
k={'panel_id':p['panel_id'],'sha256':p['sha256'],'expected':{f'F09-{i:02d}':v for i,v in enumerate(expected,1)}}
root=Path('experiments/release-candidate-v0.9');(root/'fresh-session-inputs.json').write_text(json.dumps(p,indent=2)+'\n');(root/'private-fresh-session-key.json').write_text(json.dumps(k,indent=2)+'\n')
print(json.dumps({'panel_id':p['panel_id'],'sha256':p['sha256'],'inputs':len(cases)}))
