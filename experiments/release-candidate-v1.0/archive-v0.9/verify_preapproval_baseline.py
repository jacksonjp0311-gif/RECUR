import json
from pathlib import Path
from exact_receipts_v09 import verify_receipt
p=Path('experiments/release-candidate-v0.9');raw=json.loads((p/'preapproval-baseline-raw.json').read_text());key=json.loads((p/'private-mixed-panel-key.json').read_text())
rows=[json.loads(r['result']['content'][0]['text']) for r in raw['responses']]
for r in rows: assert verify_receipt(r)
expected={x['case_id']:x['expected'] for x in key['cases']}
assert [r['status'] for r in rows]==['pass','miss','miss','pass','pass','miss','miss','miss','pass']
assert all(r['receipt_sha256'] for r in rows)
for i in (0,3,4,8):
 exp=expected[f'V09-{i+1:02d}']; row=rows[i]
 for k,v in exp.items(): assert row.get(k)==v, (i,k,row.get(k),v)
raw['receipt_hashes_verified']=True;raw['checks']={'all_v3_hashes_valid':True,'honest_misses':5,'positive_preexisting_procedures':4,'four_preexisting_outputs_match_independent_controls':True}
(p/'preapproval-baseline-raw.json').write_text(json.dumps(raw,indent=2)+'\n')
print(json.dumps(raw['checks']))
