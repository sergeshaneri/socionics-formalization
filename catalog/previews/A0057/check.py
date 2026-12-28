from pathlib import Path
import ast, csv, json, zipfile
from itertools import combinations, product
from collections import Counter
here = Path(__file__).resolve().parent
fig = json.loads((here/'content.json').read_text('utf8'))['figures']
z = zipfile.ZipFile(here.parents[2]/'agent-researches'/'2026-10-01_8T9-four-corefree-actions.zip')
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
def conjugates(h):
    return {mul(mul(g,h),tuple(g.index(x) for x in X)) for g in G}
classes = {frozenset(conjugates(h)) for h in G if h!=e and mul(h,h)==e}
assert Counter(map(len,classes)) == {1:3,2:4}
assert [g for g in G if not g[0]] == [e,G[1]]
assert fig[0]['mapping']==list(G[1])
reps=[1,4,9,12]
assert len({frozenset(conjugates(G[i])) for i in reps})==4
for k,i in enumerate(reps):
    H=conjugates(G[i]); assert len(H)==2
    assert set(fig[1]['rows'][k][1:])=={r[G.index(g)]['relation'] for g in H}
