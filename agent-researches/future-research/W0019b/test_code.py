from analyze import *
import unittest

class Check(unittest.TestCase):
    def test_primary(self):
        self.assertEqual(len(M),16)
        self.assertEqual(len(set(G)),16)
        for g in G: self.assertEqual(sorted(g),list(F))
        for x,m in M.items():
            self.assertEqual(sorted(m),sorted(M['ИЛЭ']))
            self.assertEqual(len(set(m)),8)
            self.assertEqual(Counter(d(x,y) for y in M),{0:1,4:2,8:13})
            for y in M:
                self.assertEqual(tuple(M[y][i] for i in G[delta(x,y)]),m)
        for i,g in enumerate(G):
            self.assertEqual(tuple(j for j in F if j==g[j]),{0:F,6:E,12:O}.get(i,()))
            self.assertEqual(len({(g[j]-j)%2 for j in F}),1)
        for i in F: self.assertEqual(set(Counter(m[i] for m in M.values()).values()),{2})
    def test_masks(self):
        for _,a,b,n,z in masks():
            self.assertEqual(n,16 if a*b else 8 if a+b else 1)
            self.assertEqual(z,min(a,b))
    def test_counts(self):
        for a,b in product(range(5),repeat=2):
            words,events=Counter(),Counter()
            for _,_,t,n,h,w,r in lists(a,b):
                words[t]+=w
                events[t]+=r
                if 2*t<min(a,b): self.assertLessEqual(n,1)
            for t in range(a+b+1):
                self.assertEqual(words[t],8**(a+b))
                self.assertEqual(events[t],16*comb(a+b,t)*7**t)
            if a+b<=4:
                S=O[:a]+E[:b]
                check=Counter()
                for word in product(M['ИЛЭ'],repeat=a+b):
                    ds=Counter(sum(m[i]!=s for i,s in zip(S,word)) for m in M.values())
                    n=0
                    for t in range(a+b+1):
                        n+=ds[t]
                        check[t,n,ds[t]]+=1
                self.assertEqual(check,{(t,n,h):w for _,_,t,n,h,w,_ in lists(a,b)})
    def test_groups(self):
        self.assertEqual(Counter(map(len,subgroups())),{1:1,2:11,4:15,8:7,16:1})
        for H in subgroups():
            self.assertEqual(pair_distance(H,4,4,4,4),4 if H&{6,12} else 8)
            self.assertEqual(pair_distance(H,4,4,4,4,True),4 if H&{6,12} else 8 if len(H)>1 else float("inf"))
            for x in M:
                A=[y for y in M if delta(x,y) in H]
                self.assertEqual(len(A),len(H))
                self.assertEqual(min((d(y,z) for y,z in combinations(A,2)),default=99),4 if H&{6,12} else 8 if len(H)>1 else 99)
    def test_joint(self):
        for r,g in enumerate(G):
            swap=g[0]%2
            for a,b,c,e in product(range(5),repeat=4):
                self.assertEqual(pair_distance([r],a,b,c,e),min(a+e,b+c) if swap else min(a+c,b+e))
        for R in [range(16),[4,14],[0,6],[3,5,12]]:
            A=[(x,y) for x,y in product(M,repeat=2) if delta(x,y) in R]
            for a,b,c,e in [(1,0,0,1),(3,2,1,1),(4,4,4,4)]:
                self.assertEqual(pair_distance(R,a,b,c,e),min(d(x,u,O[:a]+E[:b])+d(y,v,O[:c]+E[:e]) for (x,y),(u,v) in combinations(A,2)))
        self.assertEqual(pairs(candidates({1:'ЧИ'},0),candidates({1:'ЧИ'},0)),{0:2,12:2})
        self.assertEqual(pairs(candidates({1:'ЧИ'},0),candidates({2:'БЛ'},0)),{0:1,6:1,12:1,10:1})
if __name__=='__main__': unittest.main()
