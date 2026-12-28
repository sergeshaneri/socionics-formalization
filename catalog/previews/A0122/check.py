from pathlib import Path
from itertools import combinations, permutations, product
from collections import Counter
import json, zipfile
root=Path(__file__).resolve().parents[3]
def j(name='verification-results.json'):
    with zipfile.ZipFile(root / ARCHIVE) as f:
        return json.loads(f.read(name))
ARCHIVE='agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-10-23_mathematical-socionics-verification.zip'
I=tuple(range(8))
def mul(x,y):return tuple(x[i] for i in y)
s=(1,2,3,0,5,6,7,4);d=(4,5,6,7,0,1,2,3);k=(0,3,2,1,4,7,6,5)
p=(0,1,2,3,5,6,7,4);dg=(5,6,7,4,3,0,1,2)
G={I}
for _ in range(16):G.update([mul(x,y) for x in G for y in (s,d,k)])
assert len(G)==16 and dg not in G and mul(p,d)==mul(dg,p) and mul(p,s)==mul(s,p)
H=[{I,*t} for t in combinations(G-{I},3) if all(mul(x,y) in {I,*t} for x in t for y in t)]
L,R=[{frozenset(frozenset(mul(h,g) if side else mul(g,h) for h in u) for g in G) for u in H} for side in (0,1)]
assert (len(L),len(R),len(L&R),len(L|R))==(15,15,7,23)
print('15 + 15 - 7 = 23; p d = dG p')
