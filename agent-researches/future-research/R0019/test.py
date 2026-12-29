import unittest
from compare import *
class Check(unittest.TestCase):
 def setUp(self):
  self.x,self.rows=build()
 def test_domain(self):
  self.assertEqual(len(self.x),128)
  self.assertEqual(Counter(x[3:6] for x in self.x),Counter({a:16 for a in it.product([-1,1],repeat=3)}))
  self.assertEqual(Counter(x[1:3] for x in self.x),Counter({(f,a):2 for f in range(1,9) for a in D.values()}))
 def test_transfer(self):
  self.assertEqual({r[-1] for r in self.rows},{'18362547'})
  self.assertTrue(all(x[9]==x[11] for x in self.x))
  self.assertEqual(self.rows[0][1:6],['+-+--+-+','+-+-+-+-','++++----','++++----','++++++++'])
 def test_examples(self):
  for key,n,expected in [('G1990',16,[0,0,0,8,8,8]),('V2019',32,[16,16,16,0,0,0]),('E2007',3,[0,3,1,1,2,1])]:
   g=[x for x in audit(self.x) if x[0]==key]
   self.assertEqual(len(set(tuple(x[1:3]) for x in g)),n)
   self.assertEqual(list(map(sum,list(zip(*g))[5:])),expected)
 def test_distances(self):
  for i,j in it.combinations(range(6,11),2):
   self.assertEqual(sum(x[i]!=x[j] for x in self.x),64)
 def test_panels(self):
  for k,inv,n in [(2,False,0),(3,False,28),(3,True,0),(4,True,56)]:
   self.assertEqual(len(list(panels(self.x,k,inv))),n)
 def test_factors(self):
  for z in read('diff'):
   i,j=[6+'EBALGH'.index(k) for k in z['pair']]
   for x in self.x:
    m=dict(zip('TRC1',(*x[3:6],1)))
    self.assertEqual(x[i]!=x[j],sum(m[a]<0 for a in z['factor'])%2==1)
if __name__=='__main__':unittest.main()
