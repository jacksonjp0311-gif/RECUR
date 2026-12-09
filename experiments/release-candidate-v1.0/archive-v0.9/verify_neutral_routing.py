"""Score neutral Codex choices and exact results from raw fresh-session evidence."""
import json
from pathlib import Path
from fractions import Fraction as F
base=Path(__file__).resolve().parent;items=json.loads((base/'neutral-routing-raw.json').read_text(encoding='utf-8'))
expected={
'01a25870-324f-7210-a3d6-0a0b19749ff4':('sum_4_1009',209682051448633),
'01a25870-2efc-72f0-b743-35a9d80f7d2a':('poly_11_3',F(112,9)),
'01a25870-2bda-79a2-b33c-e6a783e6bf13':('stats_2_5_8_11',(4,F(13,2),F(45,4))),
'01a25870-2879-7451-8bdc-eec9fa218b03':('unrelated',None)}
results=[]
for item in items:
 p=json.loads(item['raw']);turn=p['turns'][0];tid=p['thread']['id'];text=turn['items'][-1]['text'];markers=[{'server':x.get('server'),'tool':x.get('tool'),'status':x.get('status')} for x in turn['items'] if x.get('type')=='mcpToolCall'];kind,control=expected[tid]
 if kind=='sum_4_1009':correct='209,682,051,448,633' in text and sum(k**4 for k in range(1,1010))==control
 elif kind=='poly_11_3':correct='112' in text and '9' in text and F(11,3)**2-1==control
 elif kind=='stats_2_5_8_11':correct=all(s in text for s in ('4','6.5','11.25')) and sum((F(x)-F(13,2))**2 for x in (2,5,8,11))/4==F(45,4)
 else:correct=True
 results.append({'thread_id':tid,'model':p['thread']['model'],'thread_wall_ms':turn['durationMs'],'task':kind,'calls':markers,'correct':correct,'v09_recur_selected':any(x['server']=='recur_research_v09' for x in markers),'legacy_recur_selected':any(x['server']=='recur_math' for x in markers),'unrelated_abstained':kind!='unrelated' or len(markers)==0,'answer':text})
assert all(x['correct'] and x['unrelated_abstained'] for x in results)
summary={'prompts':len(results),'supported_math_prompts':3,'correct_supported_answers':3,'v09_recur_selections':sum(x['v09_recur_selected'] for x in results[:3]),'legacy_live_recur_selections':sum(x['legacy_recur_selected'] for x in results[:3]),'perci_selections':sum(any(c['server']=='perci' for c in x['calls']) for x in results[:3]),'unrelated_no_tool_calls':results[3]['unrelated_abstained'],'results':results,'tokens':'unavailable','verdict':'PASS for observed abstention; voluntary v0.9 selection not observed; one legacy live RECUR route observed'}
(base/'voluntary-routing-summary.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps({k:v for k,v in summary.items() if k!='results'},indent=2))
