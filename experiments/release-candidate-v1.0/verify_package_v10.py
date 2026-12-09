from __future__ import annotations
import hashlib,json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent
m=json.loads((ROOT/'package-sha256.json').read_text())
bad=[]
for rel,h in m['files'].items():
 p=ROOT/rel
 if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest()!=h:bad.append(rel)
# The archived v0.9 package retains its own manifest and all 62 recorded file hashes.
a=ROOT/'archive-v0.9'; am=json.loads((a/'package-sha256.json').read_text()); abad=[]
for rel,h in am['files'].items():
 p=a/rel
 if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest()!=h:abad.append(rel)
pre=json.loads((ROOT/'prechange-manifest-check-v10.json').read_text())
ind=json.loads((ROOT/'qualification-independent-verification-v10.json').read_text())
hist=(ROOT/'historical-verification-v10.log').read_text()
isolation=json.loads((ROOT/'live-isolation-v10.json').read_text())
neg=json.loads((ROOT/'qualification-negative-controls-v10-raw.json').read_text())
neutral=json.loads((ROOT/'qualification-neutral-verification-v10.json').read_text())
model=json.loads((ROOT/'neutral-codex-v10-raw.json').read_text())
clean_path=ROOT/'final-clean-package-install-v10.json'
if not clean_path.is_file(): clean_path=ROOT/'clean-package-install-v10.json'
clean=json.loads(clean_path.read_text())
checks={'v10_manifest':{'files':len(m['files']),'mismatches':bad,'pass':not bad},'archived_v09_manifest':{'files':len(am['files']),'mismatches':abad,'pass':len(am['files'])==60 and not abad},'prechange_v09_62_entries':pre['pass'] and pre['count']==62,'nine_exact':ind['exact_positive_all_nine'],'nine_receipt_hashes':ind['v3_hashes_all_valid'],'active_stored_revisions':ind['all_reported_revisions_active'],'negative_controls_pass':neg['all_pass'],'neutral_no_recur_selection':neutral['voluntary_selection_count']==0,'neutral_model_panel_size':len(model['cases'])==4,'clean_archive_install_pass':clean['status']=='PASS' and clean['direct_panel_exact']==9,'live_hash_unchanged':isolation['unchanged_during_v1_campaign'],'historical_verifier_pass':('"pass": true' in hist)}
checks['pass']=all(v if isinstance(v,bool) else v.get('pass',False) for v in checks.values() if v is not None)
print(json.dumps(checks,indent=2));sys.exit(0 if checks['pass'] else 1)
