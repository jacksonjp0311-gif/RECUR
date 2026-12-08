import tempfile, pathlib, unittest
from math_library import Library,verify
class Tests(unittest.TestCase):
 def test_acquisition(self):
  with tempfile.TemporaryDirectory() as d:
   p=pathlib.Path(d)/'test.db';l=Library(p)
   self.assertEqual(l.query(2,100)['status'],'miss');self.assertEqual(l.admit(2,['0','1/6','1/2','1/3'])['status'],'pass');l.close()
   l=Library(p)
   for n in range(101,201):self.assertEqual(l.query(2,n)['value'],sum(i*i for i in range(1,n+1)))
   self.assertEqual(l.admit(2,['0','0','0','1'])['status'],'fail');self.assertEqual(l.query(2,17)['value'],1785)
   self.assertEqual(l.query(4,100)['status'],'miss');l.close()
if __name__=='__main__':unittest.main()
