from pathlib import Path
import ast, csv, json, zipfile
from itertools import combinations, product
from collections import Counter
here = Path(__file__).resolve().parent
fig = json.loads((here/'content.json').read_text('utf8'))['figures']
z = zipfile.ZipFile(here.parents[2]/'agent-researches'/'2026-10-01_8T9-permutation-passport.zip')
assert z.testzip() is None
def text(name):
    return z.read(next(k for k in z.namelist() if k.endswith(name))).decode('utf-8-sig')
def rows(name):
    return list(csv.DictReader(text(name+'.csv').splitlines()))
X = range(8)
def mul(g,h):
    return tuple(g[x] for x in h)
r = rows('intertype_permutations')
G = [tuple(int(t[str(j+1)])-1 for j in X) for t in r]
e = tuple(X)
assert len(set(G)) == 16 and all(mul(g,h) in G for g in G for h in G)
codes=[]
for v in product(range(2),repeat=7):
    a=(0,*v)
    if all(len({a[g[x]]^a[x] for x in X})==1 for g in G): codes.append(a)
assert len(codes)==4
n,m,t=[tuple(map(int,row)) for row in fig[0]['cells']]
assert set(codes)=={n,m,t,(0,)*8}
for g,row in zip(G,r):
    for x in X:
        assert n[g[x]]^n[x]==int(row['I']) and m[g[x]]^m[x]==int(row['E'])
        assert t[x]==m[x]^n[x]
assert fig[1]['mapping']==list(G[8])
