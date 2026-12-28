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
models=rows('model_A'); ref=models[0]
M={t['type']:tuple(next(y for y in X if t[str(y+1)]==ref[str(x+1)]) for x in X) for t in models}
assert set(M.values())==set(G)
assert list(M['ЭИЭ'])==fig[0]['mapping'] and M['ЭИЭ']==G[7]
assert mul(G[5],G[7])==e
counts=Counter()
for g,row in zip(G,rows('elements')):
    assert int(row['fixed_points'])==sum(g[x]==x for x in X)
    seen=set(); lens=[]
    for x in X:
        if x in seen: continue
        n=0
        while x not in seen:
            n+=1; seen.add(x); x=g[x]
        lens.append(n)
    key='.'.join(map(str,sorted(lens,reverse=True)))
    assert key==row['cycle_type']; counts[key]+=1
assert [counts[k] for k in ['1.1.1.1.1.1.1.1','2.2.1.1.1.1','2.2.2.2','4.4']]==fig[1]['values']
