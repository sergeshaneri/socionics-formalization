"""Purely artificial arrays and rows. No data downloads or real analyses."""
from itertools import permutations, combinations, product
from collections import Counter
import csv, tempfile, unittest
from pathlib import Path
from protocol import init, validate, FIELDS

X=tuple(range(8))
def h(x,s):return (-1)**((x&s).bit_count()%2)
def part(p,s):
    return tuple(i for i in X if h(p[i],s)==h(p[0],s))
def system(p):return tuple(sorted(part(p,s) for s in X[1:]))
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def add(rows):return tuple(map(sum,zip(*rows)))
def scale(c,v):return tuple(c*x for x in v)
def spectrum(m):return [scale(1/8,add(scale(h(i,s),m[i]) for i in X)) for s in X]
def dist(m,i,j):
    d=sub(m[i],m[j])
    return dot(d,d)
def held(m,a):
    b=set(X)-set(a)
    u=sub(add(m[i] for i in a),add(m[i] for i in b))
    return sum(dot(sub(u,d),d) for d in (sub(m[i],m[j]) for i,j in product(a,b)))/48
def predict(m,n,p):
    total=0
    for i,j in combinations(X,2):
        pairs=[(k,l) for k,l in combinations(X,2) if i not in (k,l) and j not in (k,l) and p[k]^p[l]==p[i]^p[j]]
        assert len(pairs)==3
        total+=(dist(n,i,j)-sum(dist(m,k,l) for k,l in pairs)/3)**2
    return total/28

class Algebra(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.reps={}
        cls.count=Counter()
        for p in permutations(X):
            key=system(p)
            cls.reps.setdefault(key,p)
            cls.count[key]+=1
    def test_orbit(self):
        self.assertEqual(len(self.count),30)
        self.assertEqual(set(self.count.values()),{1344})
        c=Counter(a for sys in self.reps for a in sys)
        self.assertEqual((len(c),set(c.values())),(35,{6}))
    def test_triples_and_matchings(self):
        basis=[abc for abc in combinations(X[1:],3) if len({tuple(h(i,j) for j in abc) for i in X})==8]
        self.assertEqual(len(basis),28)
        self.assertEqual(len({(h(i,1),h(i,6),h(i,7)) for i in X}),4)
        matchings={tuple((i,j) for i,j in combinations(X,2) if p[i]^p[j]==g)
                   for p in self.reps.values() for g in X[1:]}
        self.assertEqual(len(matchings),105)
    def test_walsh(self):
        for d in (3,4):
            q=range(2**d)
            for i,j in product(q,q):
                self.assertEqual(sum(h(i,s)*h(j,s) for s in q),len(q)*int(i==j))
                if i!=j:self.assertEqual(sum(h(i,s)!=h(j,s) for s in q),len(q)//2)
    def test_margin_and_energy(self):
        m=[(i*i+3,i%3,5-i) for i in X]
        for sys,p in self.reps.items():
            b=spectrum([m[i] for i in p])
            self.assertEqual([add(scale(h(i,s),b[s]) for s in X) for i in X],[m[i] for i in p])
            self.assertAlmostEqual(sum(dot(t,t) for t in b),sum(dot(t,t) for t in m)/8)
            self.assertAlmostEqual(sum(held(m,a) for a in sys),0)
    def test_nonconstant_and_degenerate(self):
        m=[tuple(h(i,s)*2**s for s in X[1:]) for i in X]
        self.assertEqual(sum(predict(m,m,p)==0 for p in self.reps.values()),1)
        n=[tuple(int(i==j) for j in X) for i in X]
        self.assertEqual(set(predict(n,n,p) for p in self.reps.values()),{0})
    def test_brier_difference(self):
        for vals in ((0,1,1),(0,0),(1,)):
            q=sum(vals)/len(vals)
            self.assertAlmostEqual((.8-q)**2-(.4-q)**2,sum((.8-y)**2-(.4-y)**2 for y in vals)/len(vals))
    def test_saturated_ridge(self):
        # Seven nonconstant columns and unpenalized intercept.
        for i in X:
            for j in X:
                if i!=j:self.assertEqual(sum(h(i,s)*h(j,s) for s in X[1:]),-1)
class Draft(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.d=Path(tmp.name);init(self.d)
    def row(self,k,*values):
        with (self.d/(k+'.csv')).open('a',newline='',encoding='utf-8') as f:
            csv.writer(f).writerow(list(values)+['']*(len(FIELDS[k])-len(values)))
    def test_empty(self):
        validate(self.d)
        with self.assertRaises(ValueError):validate(self.d,True)
    def test_leak(self):
        self.row('sources','S','urn:toy','v','2026-01-01','0'*64,'synthetic','toy','toy')
        for i,role in enumerate(['train','test']):
            word='x'+str(i)
            self.row('items',word,'S','row',word,word,'NOUN','f','word')
            self.row('splits',str(i),'L',1,1,'items',word,role)
        with self.assertRaisesRegex(ValueError,'leak'):validate(self.d)
    def test_known(self):
        self.row('sources','S','urn:toy','v','2026-01-01','0'*64,'synthetic','toy','toy')
        self.row('items','x','S','row','x','x','NOUN','f','word')
        for i,role in enumerate(['train','test']):
            k='k'+str(i)
            self.row('contexts',k,'S','x',k,k,k,k,'t','g','p','local',0,1,1,'random')
            self.row('splits',k,'K',1,1,'contexts',k,role)
        validate(self.d)
    def test_new_family_leak(self):
        self.row('sources','S','urn:toy','v','2026-01-01','0'*64,'synthetic','toy','toy')
        for i,role in enumerate(['train','test']):
            k='k'+str(i)
            self.row('items',k,'S','row',k,k,'NOUN','f','word')
            self.row('contexts',k,'S',k,k,k,k,k,'t','g','p','local',0,1,1,'random')
            self.row('splits',k,'U',1,1,'contexts',k,role)
        with self.assertRaisesRegex(ValueError,'leak'):validate(self.d)
    def test_person_leak(self):
        self.row('people','p','local','g','two')
        for i,role in enumerate(['train','test']):
            k='k'+str(i)
            self.row('texts',k,'p',k,k,'genre',k,k,'local')
            self.row('splits',k,'T',1,1,'texts',k,role)
        with self.assertRaisesRegex(ValueError,'leak'):validate(self.d)
    def test_code_level(self):
        self.row('sources','S','urn:toy','v','2026-01-01','0'*64,'synthetic','toy','toy')
        self.row('codebook','c','tim','x','ref','S','+','v1')
        self.row('codes','id','aspect','thing','c','1')
        with self.assertRaisesRegex(ValueError,'wrong level'):validate(self.d)
    def test_bad_ref(self):
        self.row('items','x','NONE','row','x','x','NOUN','f','word')
        with self.assertRaisesRegex(ValueError,'bad FK'):validate(self.d)
if __name__=='__main__':unittest.main(verbosity=2)
