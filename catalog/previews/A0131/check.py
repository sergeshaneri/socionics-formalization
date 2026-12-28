from pathlib import Path
from itertools import combinations, permutations, product
from collections import Counter
import json, zipfile
root=Path(__file__).resolve().parents[3]
def j(name='verification-results.json'):
    with zipfile.ZipFile(root / ARCHIVE) as f:
        return json.loads(f.read(name))
ARCHIVE='agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-11-06_mathematical-socionics-verification.zip'
I=tuple(range(8))
def mul(x,y):return tuple(x[i] for i in y)
s=(1,2,3,0,5,6,7,4);d=(4,5,6,7,0,1,2,3);k=(0,3,2,1,4,7,6,5)
p=(0,1,2,3,5,6,7,4);dg=(5,6,7,4,3,0,1,2)
G={I}
for _ in range(16):G.update([mul(x,y) for x in G for y in (s,d,k)])
assert len(G)==16 and dg not in G and mul(p,d)==mul(dg,p) and mul(p,s)==mul(s,p)
def split(b):return frozenset((frozenset(b),frozenset(set(I)-set(b))))
S={u['id']:frozenset(split({i-1 for i in b[0]}) for b in u['partitions']) for u in j('function-affine-source.json')['systems']}
O=set()
for u in S.values():
 orb={frozenset(split({g[i] for i in next(iter(b))}) for b in u) for g in G}
 O.add(tuple(i for i,v in S.items() if v in orb))
assert O=={tuple(o['systems']) for o in j()['affine']['orbits']}
for h in [{I,k,d,mul(k,d)},{I,k,mul(s,s),mul(k,mul(s,s))}]:
 R=[{mul(t,x) for t in h} for x in (I,s,mul(s,s),mul(s,mul(s,s)))] if d in h else list({frozenset(mul(t,x) for t in h) for x in G})
 print([[len({mul(y,tuple(x.index(i) for i in I)) for x in a for y in b}) for b in R] for a in R])
print(sorted(O))
