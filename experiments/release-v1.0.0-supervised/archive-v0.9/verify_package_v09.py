"""Check immutable historical evidence and current v0.9 package contents."""
import hashlib,json,sys
from pathlib import Path
root=Path(__file__).resolve().parent
repo=root.parents[1]
def check_manifest(folder,name):
 d=repo/folder;m=json.loads((d/name).read_text());bad=[]
 for rel,h in m['files'].items():
  p=d/rel
  if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest()!=h:bad.append(rel)
 return {'files':len(m['files']),'mismatches':bad,'pass':not bad}
v08=check_manifest(Path('experiments/release-candidate-v0.8'),'package-sha256.json')
m=json.loads((root/'package-sha256.json').read_text());bad=[]
for rel,h in m['files'].items():
 p=root/rel
 if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest()!=h:bad.append(rel)
v09={'files':len(m['files']),'mismatches':bad,'pass':not bad}
lifecycle=json.loads((repo/'experiments/release-candidate-v0.8/interpolation-admission-lifecycle.json').read_text())
# Full per-receipt verification is also covered by test_math_mcp_research_v09.py.
from exact_receipts_v09 import verify_receipt
legacy=[e['receipt'] for e in lifecycle['events'] if isinstance(e.get('receipt'),dict)]
legacy_ok=bool(legacy) and all(verify_receipt(x) for x in legacy)
baseline=json.loads((root/'preapproval-baseline-raw.json').read_text())
invalid=json.loads((root/'malformed-and-unknown-raw.json').read_text())
mixed=json.loads((root/'mixed-panel-verification-v09.json').read_text())
fresh=json.loads((root/'fresh-session-verification-v09.json').read_text())
selection=json.loads((root/'voluntary-routing-summary.json').read_text())
restoration=json.loads((root/'live-db-restoration.json').read_text())
registration=json.loads((root/'codex-registration-restoration.json').read_text())
checks={'v08_manifest':v08,'v09_manifest':v09,'legacy_receipts_verified':len(legacy) if legacy_ok else 0,'preapproval_honest_misses':baseline['checks']['honest_misses'],'malformed_rejected':invalid['all_invalid_calls_rejected'],'branch_initially_identical_to_v08':json.loads((root/'database-branch-integrity.json').read_text())['database_files_identical_at_checkpoint'],'mixed_panel':{'correct':mixed['exact_independent_controls_passed'],'receipts':mixed['receipt_v3_hashes_valid'],'fresh_process_repeat':mixed['fresh_process_repeat']['exact_results_equal']},'fresh_codex':{'correct':fresh['correct'],'valid_receipts':fresh['valid_v3_receipts'],'revision_matches':fresh['active_revision_matches']},'neutral_selection':{'v09_calls':selection['v09_recur_selections'],'unrelated_no_calls':selection['unrelated_no_tool_calls']},'live_restoration':{'event_rows_removed':restoration['side_effect_events_removed'],'prior_rows_unchanged':restoration['all_preexisting_event_rows_unchanged'],'hash_same_since_restoration':restoration['unchanged_since_restoration'],'byte_restore_unavailable':restoration['exact_file_bytes_restored']!='verified'},'temp_registration_removed':not registration['temporary_registration_present_after_removal']}
checks['pass']=v08['pass'] and v09['pass'] and legacy_ok and checks['malformed_rejected'] and checks['branch_initially_identical_to_v08'] and checks['mixed_panel']['correct']==9 and checks['mixed_panel']['receipts']==9 and checks['fresh_codex']['correct']==9 and checks['fresh_codex']['valid_receipts']==9 and checks['neutral_selection']['unrelated_no_calls'] and checks['temp_registration_removed']
print(json.dumps(checks,indent=2));sys.exit(0 if checks['pass'] else 1)
