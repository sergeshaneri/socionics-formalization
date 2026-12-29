import audit,csv,unittest
from pathlib import Path
from collections import Counter
def out(n):
 with open('out/'+n+'.csv',encoding='utf8') as f:return list(csv.DictReader(f))
class Check(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  audit.run()
  cls.r=out('pairs')
  cls.m={(int(t['i']),int(t['j'])):t['relation'] for t in cls.r}
 def test_inverse(self):
  self.assertEqual(Counter(self.m.values()),{k:16 for k in set(self.m.values())})
  self.assertEqual(len(set(self.m.values())),16)
  for t in self.r:
   i,j=int(t['i']),int(t['j'])
   self.assertEqual(self.m[j,i],t['relation'].translate(str.maketrans('+-','-+')))
   self.assertEqual(t['A0246_id'],next(a['A_en'] for a in audit.read('pairs') if a['B_en']=='ILE' and a['permutation']==t['permutation']))
 def test_delta(self):
  errors=Counter((x['naive'],x['relation']) for x in self.r if x['relation']!=x['naive'])
  self.assertEqual(sorted(errors.values()),[8]*8)
  for i in range(16):
   for j,c in enumerate('ID DU AC MI QI CF SE EX'.split()):
    self.assertEqual(self.m[i,i^(j if j<4 else j+4)],c)
 def test_plates(self):
  self.assertEqual(Counter((a['source'],a['P']) for a in out('masks')),{('839','5'):4,('fig1','7'):8,('fig1','13'):4,('fig2','6'):8})
  self.assertEqual(Counter((a['fig'],a['code']) for a in out('edges')),{('3','SE'):16,('4','CF'):16,('5','S+'):16,('6','B+'):12,('6','S+'):4})
  self.assertEqual([r['TIM'] for r,t in zip(audit.read('geometry'),audit.read('p')) if r['fig1_label']!=t['label']],['СЛИ'])
 def test_corpus(self):
  self.assertEqual(set(x['A0251_pair'] for x in self.r),set(x['pair'] for x in audit.read('coverage')))
  self.assertEqual(sum(int(x['en'])>0 for x in audit.read('coverage')),81)
  self.assertEqual([x['table'] for x in audit.read('C01') if x['computed']!=x['printed']],['12'])
 def test_symmetry(self):
  for m in [1,-1]:
   for k in range(4):
    same=sum(int(r['count']) for r in out('symmetry') if r['m']==str(m) and r['k']==str(k) and r['before']==r['after'])
    self.assertEqual(same,256 if (m,k) in [(1,0),(-1,1)] else 128)
if __name__=='__main__':unittest.main()
