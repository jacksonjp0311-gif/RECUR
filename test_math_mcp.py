import tempfile,pathlib,subprocess,sys,json,unittest
from math_library import Library
class Protocol(unittest.TestCase):
 def test_stdio(self):
  with tempfile.TemporaryDirectory() as d:
   db=pathlib.Path(d)/'m.db';lib=Library(db);lib.admit(1,['0','1/2','1/2']);lib.close()
   req=[{'jsonrpc':'2.0','id':1,'method':'initialize','params':{'protocolVersion':'2024-11-05'}},{'jsonrpc':'2.0','id':2,'method':'tools/list'},{'jsonrpc':'2.0','id':3,'method':'tools/call','params':{'name':'recur_power_sum','arguments':{'power':1,'n':20}}}]
   r=subprocess.run([sys.executable,'-B','math_mcp.py','--db',str(db)],input='\n'.join(map(json.dumps,req))+'\n',text=True,capture_output=True,check=True,timeout=10)
   a,b,c=map(json.loads,r.stdout.splitlines());self.assertEqual(a['result']['serverInfo']['name'],'RECUR');self.assertEqual(len(b['result']['tools']),1);self.assertEqual(json.loads(c['result']['content'][0]['text'])['value'],210)
if __name__=='__main__':unittest.main()
