from pathlib import Path
from itertools import combinations, permutations, product
from collections import Counter
import json, zipfile
root=Path(__file__).resolve().parents[3]
def j(name='verification-results.json'):
    with zipfile.ZipFile(root / ARCHIVE) as f:
        return json.loads(f.read(name))
ARCHIVE='agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-10-30_mathematical-socionics-verification.zip'
G=range(16)
def m(x,y):return x^y^((x&2)*(y&1)*4)
H=[{0,*t} for t in combinations(range(1,16),3) if all(m(x,y) in {0,*t} for x in t for y in t)]
B={frozenset(m(h,g) for h in u):frozenset(u) for u in H for g in G}
assert len(B)==60
D=Counter();A=Counter()
for t in combinations(B,4):
 if len(set().union(*t))!=16:continue
 n=len({B[b] for b in t});D[n]+=1
 if all(frozenset(m(g,x) for x in b) in t for b in t for g in G):A[n]+=1
assert D=={1:15,2:114,3:32,4:56} and A=={1:7,2:8}
print(D,A)
