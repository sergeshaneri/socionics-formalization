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
M=rows('model_A'); traits=rows('reinin_traits')
coords=[0,6,3,5,4,2,7,1]
planes=[set(s) for s in combinations(X,4) if not (coords[s[0]]^coords[s[1]]^coords[s[2]]^coords[s[3]])]
assert len(planes)==14 and all({g[x] for x in b} in planes for b in planes for g in G)
for t,b in zip(M,traits):
    assert t['type']==b['type']
    a,c=[{int(x) for x in '12345678' if t[x] in pair} for pair in [('ЧИ','БС'),('ЧС','БИ')]]
    plus,minus={1,4,5,8},{2,3,6,7}
    assert (a<=plus and c<=minus)==(b['Беспечность']=='1')
    assert (a<=minus and c<=plus)==(b['Беспечность']=='0')
    if t['type'] in fig[0]['rows']:
        assert [str(int(x in a))+str(int(x in c)) for x in range(1,9)]==fig[0]['cells'][fig[0]['rows'].index(t['type'])]
sets=[]
for group in (G,[tuple(g.index(x) for x in X) for g in G]):
    counts=Counter(); classes=set()
    for line in combinations(X,2):
        for plane in planes:
            mask=[{g[x] for x in line}<=plane for g in group]
            counts[sum(mask)]+=1
            if sum(mask)==8: classes.add(tuple(x^mask[0] for x in mask))
    assert [counts[i] for i in (0,4,8)]==fig[1]['values'] and len(classes)==11
    sets.append(classes)
assert len(sets[0]&sets[1])==3 and len(sets[0]|sets[1])==19
