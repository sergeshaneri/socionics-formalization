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
systems=set()
for n in (2,4):
    for rest in combinations(range(1,8),n-1):
        orbit={tuple(sorted(g[x]+1 for x in (0,*rest))) for g in G}
        if len(orbit)*n==8:
            systems.add('|'.join(''.join(map(str,b)) for b in sorted(orbit)))
assert len(systems)==6
assert fig[0]['mapping']==list(G[10])
for row in fig[1]['rows']:
    systems.remove(row[0]); blocks=row[0].split('|')
    images={tuple(blocks.index(''.join(sorted(str(g[int(x)-1]+1) for x in b))) for b in blocks) for g in G}
    assert [str(16//len(images)),str(len(images))]==row[1:]
assert not systems
