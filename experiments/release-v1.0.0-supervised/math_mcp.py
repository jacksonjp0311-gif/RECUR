"""Minimal stdio MCP endpoint for bounded mathematical queries only."""
import argparse,json,sys
from math_library import Library,VERSION
TOOL={'name':'recur_power_sum','description':'Evaluate a reviewed integer power-sum formula. Returns miss if not present. No external actions.','inputSchema':{'type':'object','properties':{'power':{'type':'integer','minimum':1,'maximum':8},'n':{'type':'integer','minimum':0,'maximum':1000000}},'required':['power','n'],'additionalProperties':False}}
def serve(lib):
 for line in sys.stdin:
  try:
   req=json.loads(line);method=req.get('method');rid=req.get('id')
   if 'id' not in req:continue
   if method=='initialize':
    result={'protocolVersion':'2024-11-05','capabilities':{'tools':{}},'serverInfo':{'name':'RECUR','version':VERSION}}
   elif method=='ping':result={}
   elif method=='tools/list':result={'tools':[TOOL]}
   elif method=='tools/call':
    p=req.get('params',{});a=p.get('arguments',{})
    if p.get('name')!=TOOL['name'] or set(a)!= {'power','n'}:raise ValueError('unsupported arithmetic query')
    result={'content':[{'type':'text','text':json.dumps(lib.query(a['power'],a['n']))}]}
   else:raise ValueError('unsupported method')
   out={'jsonrpc':'2.0','id':rid,'result':result}
  except (ValueError,TypeError,KeyError,AttributeError):out={'jsonrpc':'2.0','id':locals().get('rid'),'error':{'code':-32602,'message':'Invalid or unsupported arithmetic request'}}
  print(json.dumps(out),flush=True)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--db',required=True);args=p.parse_args();lib=Library(args.db)
 try:serve(lib)
 finally:lib.close()
