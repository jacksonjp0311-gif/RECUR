"""Verify fresh Codex receipts and exact values without using RECUR evaluators."""
import json,re,sqlite3,hashlib
from pathlib import Path
from fractions import Fraction as F
from exact_receipts_v09 import verify_receipt
base=Path(__file__).resolve().parent;db=base/'research-db'
def thread(name):return json.loads((base/name).read_text(encoding='utf-8'))
def extract(rawfile):
 p=thread(rawfile);t=p['turns'][0];txt=t['items'][-1]['text']; found={}
 for m in re.finditer(r'mcp__recur_research_v09__(recur_[a-z_]+)',txt):
  tool=m.group(1);start=txt.find('```json\n',m.end())
  if start<0:continue
  start+=len('```json\n');end=txt.find('\n```',start)
  if end<0:continue
  found[tool]=json.loads(txt[start:end])
 calls=[i for i in t['items'] if i.get('type')=='mcpToolCall' and i.get('server')=='recur_research_v09']
 return p,t,found,calls
p,t,rows,calls=extract('fresh-codex-nine-unseen-raw.json')
assert len(rows)==9 and len(calls)==9 and all(c['status']=='completed' for c in calls)
frozen=json.loads((base/'fresh-session-inputs.json').read_text());frozen_body={k:v for k,v in frozen.items() if k!='sha256'}
assert hashlib.sha256(json.dumps(frozen_body,sort_keys=True,separators=(',',':')).encode()).hexdigest()==frozen['sha256']
def normalize_args(x):
 if type(x) is int:return str(x)
 if isinstance(x,list):return [normalize_args(v) for v in x]
 if isinstance(x,dict):return {k:normalize_args(v) for k,v in x.items()}
 return x
expected_calls={c['tool']:normalize_args(c['arguments']) for c in frozen['cases']}
actual_calls={c['tool']:normalize_args(c['arguments']) for c in calls}
assert actual_calls==expected_calls,(actual_calls,expected_calls)
assert all(r['schema']=='recur.math.v3' and r['version']=='0.9.0-rc1' and r['status']=='pass' and verify_receipt(r) for r in rows.values())
# Recompute panel answers via exact elementary formulas.
n=271;assert int(rows['recur_power_sum']['value'])==sum(k**4 for k in range(1,n+1))
assert F(rows['recur_polynomial']['value'])==F(5,2)**2-1
B=[[F(1),F(-1)],[F(-1),F(2)]];rhs=[F(7,5),F(2,3)];sol=[sum(B[i][j]*rhs[j] for j in range(2)) for i in range(2)];assert list(map(F,rows['recur_linear_solve']['value']))==sol
assert F(rows['recur_sqrt_bound']['x'])==F(324,25) and F(rows['recur_sqrt_bound']['lower'])**2==F(rows['recur_sqrt_bound']['x'])==F(rows['recur_sqrt_bound']['upper'])**2
xs=[F(1,3),F(2,3),F(7,3)];mean=sum(xs)/len(xs);var=sum((x-mean)**2 for x in xs)/len(xs);st=rows['recur_statistics']['value'];assert F(st['mean'])==mean and F(st['population_variance'])==var and st['count']=='3'
assert list(map(F,rows['recur_polynomial_derivative']['derivative']))==[F(2),F(6)]
def ev(a,x):return sum(v*x**i for i,v in enumerate(a))
assert F(rows['recur_rational_integral']['value'])==ev([F(0),F(1),F(1),F(1)],F(2))-ev([F(0),F(1),F(1),F(1)],F(0))
c=rows['recur_probability_moments']['certificate'];assert F(c['expectation'])==F(7,6) and F(c['variance'])==F(17,36) and F(c['second_moment'])==F(11,6)
assert list(map(F,rows['recur_rational_polynomial_interpolate']['coefficients']))==[F(1),F(2),F(1)]
# Verify active revision IDs for every persisted procedure receipt.
def one(file,sql,args=()):
 con=sqlite3.connect(db/file)
 try:return con.execute(sql,args).fetchone()[0]
 finally:con.close()
active={
'recur_power_sum':one('reviewed-power.db',"SELECT id FROM revisions WHERE power=4 AND decision='admit' ORDER BY rowid DESC LIMIT 1"),
'recur_polynomial':one('review-provenance.db',"SELECT id FROM v09_review_revisions WHERE tool='recur_polynomial' AND decision='admit' ORDER BY rowid DESC LIMIT 1"),
'recur_linear_solve':one('review-provenance.db',"SELECT id FROM v09_review_revisions WHERE tool='recur_linear_solve' AND decision='admit' ORDER BY rowid DESC LIMIT 1"),
'recur_polynomial_derivative':one('calculus.db',"SELECT id FROM calculus_revisions WHERE kind='derivative' AND decision='admit' ORDER BY rowid DESC LIMIT 1"),
'recur_rational_integral':one('calculus.db',"SELECT id FROM calculus_revisions WHERE kind='integral' AND decision='admit' ORDER BY rowid DESC LIMIT 1"),
'recur_probability_moments':one('probability.db',"SELECT id FROM probability_revisions WHERE decision='admit' ORDER BY rowid DESC LIMIT 1"),
'recur_rational_polynomial_interpolate':one('interpolation.db',"SELECT revision FROM interpolation_reviews WHERE decision='admit' ORDER BY rowid DESC LIMIT 1")}
assert all(rows[k]['revision']==v for k,v in active.items())
# Preserve/score the contaminated first nine-tool session separately.
p0,t0,r0,c0=extract('fresh-codex-nine-tool-raw.json')
all0=[i for i in t0['items'] if i.get('type')=='mcpToolCall']
source_by_tool={c['tool']:c['server'] for c in all0}
assert source_by_tool.get('recur_power_sum')=='recur_math' and sum(1 for c in all0 if c['server']=='recur_research_v09')==8
txt0=t0['items'][-1]['text'];receipt_texts=re.findall(r'`(\{"schema".*?\})`',txt0)
assert len(receipt_texts)==9
receipts0=[json.loads(x) for x in receipt_texts]
assert all(verify_receipt(x) for x in receipts0)
assert receipts0[0]['schema']=='recur.math.v2' and receipts0[0]['value']==31442376839
assert all(x['schema']=='recur.math.v3' for x in receipts0[1:])
# Supplemental fresh Codex session confirms isolated fourth-power route.
pr=thread('fresh-codex-power-rerun-raw.json');tr=pr['turns'][0];text=tr['items'][-1]['text'];m=re.search(r'(\{[^\n]+\})',text);rr=json.loads(m.group(1))
assert rr['n']=='173' and rr['value']=='31442376839' and verify_receipt(rr)
report={'fresh_unseen_thread':p['thread']['id'],'model':p['thread']['model'],'thread_wall_ms':t['durationMs'],'isolated_calls':len(calls),'correct':len(rows),'valid_v3_receipts':len(rows),'active_revision_matches':len(active),'tool_marker_ms_by_tool':{c['tool']:c['durationMs'] for c in calls},'token_usage':'unavailable','initial_fresh_session':{'thread':p0['thread']['id'],'duration_ms':t0['durationMs'],'isolated_tool_calls':8,'live_recur_power_call_contamination':True,'retained_not_replaced':True,'all_nine_receipt_hashes_valid':len(receipts0),'live_power_value_correct':True},'supplemental_fresh_power_session':{'thread':pr['thread']['id'],'duration_ms':tr['durationMs'],'isolated_receipt_valid':True,'tool_marker_ms':next((c['durationMs'] for c in tr['items'] if c.get('type')=='mcpToolCall' and c.get('server')=='recur_research_v09'),None)},'verdict':'PASS for isolated unseen-input session; initial thread contaminated for power'}
(base/'fresh-session-verification-v09.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
