from pathlib import Path
from itertools import combinations, permutations, product
from collections import Counter
import json, zipfile
root=Path(__file__).resolve().parents[3]
def j(name='verification-results.json'):
    with zipfile.ZipFile(root / ARCHIVE) as f:
        return json.loads(f.read(name))
ARCHIVE='agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-11-27_mathematical-socionics-verification.zip'
a=j('source_inputs.json');R=a['R021']['figure4_rows'];V=a['jung_coordinates']
def edges(r):return [sum(i!=k for i,k in zip(V[x],V[y])) for line in [*r,*zip(*r)] for x,y in zip(line,line[1:])]
P=[list(permutations(line)) for line in R];P[0]=[x for x in P[0] if list(x[:2])==R[0][:2]]
S=[list(map(list,t)) for t in product(*P) if set(edges(t))=={3}];assert S==[R]
for r in j()['R021']['periodicity']:print(Counter(edges(r['grid'])))
H=[[1]]
for _ in range(4):H=[r+r for r in H]+[r+[-x for x in r] for r in H]
assert all(H[x][y]==(-1)**((x&y).bit_count()) for x in range(16) for y in range(16))
print('unique',S)
