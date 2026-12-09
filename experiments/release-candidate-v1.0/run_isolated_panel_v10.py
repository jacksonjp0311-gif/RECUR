from __future__ import annotations
import hashlib, json, os, shutil, subprocess, sys, tempfile, time
from pathlib import Path

ROOT=Path(__file__).resolve().parent
SEED=ROOT/'seed-db'
RUNS=ROOT/'runs'
SERVER=ROOT/'math_mcp_research_v10.py'
PYTHON=sys.executable
PANEL_FILE=ROOT/'heldout-panel-v10.json'
FROZEN=json.loads(PANEL_FILE.read_text(encoding='utf-8'))
PANEL={"panel_id":FROZEN['panel_id'],"cases":FROZEN['cases']}
FROZEN_BODY={k:v for k,v in FROZEN.items() if k!='sha256'}
if hashlib.sha256(json.dumps(FROZEN_BODY,sort_keys=True,separators=(",",":")).encode()).hexdigest()!=FROZEN['sha256']: raise RuntimeError('held-out panel hash mismatch')


def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def call(db, method, params=None):
 req={"jsonrpc":"2.0","id":1,"method":method}
 if params is not None:req["params"]=params
 p=subprocess.Popen([PYTHON,"-B",str(SERVER),"--research-db-dir",str(db)],cwd=ROOT,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
 started=time.perf_counter_ns()
 out,err=p.communicate(json.dumps(req,separators=(",",":"))+"\n",timeout=20)
 elapsed=time.perf_counter_ns()-started
 rows=[json.loads(x) for x in out.splitlines() if x.strip()]
 if p.returncode!=0 or len(rows)!=1: raise RuntimeError(f"server failure rc={p.returncode} out={out!r} err={err!r}")
 return rows[0],elapsed,err

def main():
 RUNS.mkdir(exist_ok=True)
 if not SEED.is_dir() or SEED.resolve().is_relative_to((Path.home()/'AppData'/'Local'/'RECUR').resolve()): raise RuntimeError('seed isolation check failed')
 panel=FROZEN
 seed_before={p.name:sha(p) for p in sorted(SEED.glob('*.db'))}
 results=[]
 shared=RUNS/'panel-shared-v6'/'research-db';shared.parent.mkdir(parents=True,exist_ok=True)
 if shared.exists():raise RuntimeError('shared disposable run exists; refusing to overwrite')
 shutil.copytree(SEED,shared)
 for case in PANEL['cases']:
  db=shared
  resolved=db.resolve()
  if not resolved.is_relative_to(RUNS.resolve()):raise RuntimeError('case db escaped disposable run root')
  db_before={p.name:sha(p) for p in sorted(db.glob('*.db'))}
  t0=time.perf_counter_ns();init,ti,_=call(db,'initialize');listing,tl,_=call(db,'tools/list')
  response,tc,stderr=call(db,'tools/call',{'name':case['tool'],'arguments':case['arguments']})
  end=time.perf_counter_ns(); content=response.get('result',{}).get('content',[])
  payload=json.loads(content[0]['text']) if content else None
  tools=listing.get('result',{}).get('tools',[])
  row={"case_id":case['case_id'],"tool":case['tool'],"arguments":case['arguments'],"db_path":str(resolved),"initialize":init,"tools_list_count":len(tools),"discovered_tool_names":[t.get('name') for t in tools],"tools_list_response":listing,"raw_call_response":response,"receipt":payload,"external_call_elapsed_ns":tc,"process_end_to_end_ns":end-t0,"stderr":stderr,"db_sha256_before":db_before,"db_sha256_after":{p.name:sha(p) for p in sorted(db.glob('*.db'))}}
  results.append(row)
 seed_after={p.name:sha(p) for p in sorted(SEED.glob('*.db'))}
 report={"panel":panel,"seed_db_sha256_before":seed_before,"seed_db_sha256_after":seed_after,"seed_unchanged":seed_before==seed_after,"cases":results}
 (shared.parent/'isolated-panel-v10-raw.json').write_text(json.dumps(report,indent=2)+"\n",encoding='utf-8')
 print(json.dumps({"seed_unchanged":report['seed_unchanged'],"cases":[{"case_id":r['case_id'],"tool":r['tool'],"status":(r['receipt'] or {}).get('status'),"elapsed_ns":r['process_end_to_end_ns'],"receipt_sha256":(r['receipt'] or {}).get('receipt_sha256')} for r in results]},indent=2))
if __name__=='__main__':main()
