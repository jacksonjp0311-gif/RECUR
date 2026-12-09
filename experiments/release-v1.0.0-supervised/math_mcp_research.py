"""Isolated RECUR math interface; bounded queries, no candidate admission."""
import argparse,json,sys,time
from pathlib import Path
from math_library import Library,receipt
from math_mcp import TOOL
from polynomial_library import PolynomialLibrary
from inverse_library import InverseLibrary
from interval_certificate import sqrt_bound
from math_reference import describe
R={"oneOf":[{"type":"integer"},{"type":"string","maxLength":40}]}
def arr(item,n):return {"type":"array","items":item,"minItems":1,"maxItems":n}
def schema(name,description,props):
 return {"name":name,"description":description,"inputSchema":{"type":"object","properties":props,"required":list(props),"additionalProperties":False}}
TOOLS=[TOOL,
 schema("recur_polynomial","Evaluate a reviewed rational polynomial; miss if not stored.",{"coefficients":arr(R,17),"x":R}),
 schema("recur_linear_solve","Solve a bounded rational linear system with a reviewed inverse; miss if not stored.",{"matrix":arr(arr(R,8),8),"rhs":arr(R,8)}),
 schema("recur_sqrt_bound","Verify a rational square-root interval.",{"x":R,"lo":R,"hi":R}),
 schema("recur_statistics","Compute exact descriptive statistics for up to 1000 rational numbers.",{"values":arr(R,1000)})]
def stats(values):
 t=time.perf_counter_ns()
 data=describe(values)
 return receipt(operation="descriptive_statistics",status="pass",value={k:str(v) for k,v in data.items()},elapsed_ns=time.perf_counter_ns()-t)
def serve(root):
 power=Library(root/"power.db");poly=PolynomialLibrary(root/"poly.db");inv=InverseLibrary(root/"inverse.db")
 funcs=dict(zip([t["name"] for t in TOOLS],[power.query,lambda coefficients,x:poly.query(coefficients,x),lambda matrix,rhs:inv.query(matrix,rhs),sqrt_bound,stats]))
 try:
  for line in sys.stdin:
   rid=None
   try:
    req=json.loads(line)
    if not isinstance(req,dict):raise ValueError("object required")
    if "id" not in req:continue
    rid=req["id"]
    method=req.get("method")
    if method=="initialize":result={"protocolVersion":"2024-11-05","capabilities":{"tools":{}},"serverInfo":{"name":"RECUR math research","version":"0.3.0-rc1"}}
    elif method=="ping":result={}
    elif method=="tools/list":result={"tools":TOOLS}
    elif method=="tools/call":
     p=req["params"];name=p["name"];args=p["arguments"]
     spec=next((t for t in TOOLS if t["name"]==name),None)
     if spec is None or not isinstance(args,dict) or set(args)!=set(spec["inputSchema"]["required"]):raise ValueError("unknown query")
     value=funcs[name](**args)
     result={"content":[{"type":"text","text":json.dumps(value)}]}
    else:raise ValueError("unsupported method")
    out={"jsonrpc":"2.0","id":rid,"result":result}
   except (ValueError,KeyError,TypeError,AttributeError,ArithmeticError):out={"jsonrpc":"2.0","id":rid,"error":{"code":-32602,"message":"Invalid or unsupported arithmetic query"}}
   print(json.dumps(out),flush=True)
 finally:
  for obj in (power,poly,inv):obj.close()
if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--research-db-dir",required=True,type=Path);args=p.parse_args()
 if not args.research_db_dir.is_dir():p.error("existing research directory required")
 serve(args.research_db_dir)
