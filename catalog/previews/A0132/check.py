from pathlib import Path
from itertools import combinations, permutations, product
from collections import Counter
import json, zipfile
root=Path(__file__).resolve().parents[3]
def j(name='verification-results.json'):
    with zipfile.ZipFile(root / ARCHIVE) as f:
        return json.loads(f.read(name))
ARCHIVE='agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-11-06_mathematical-socionics-verification.zip'
r=j('reinin-1996.json');M=r['table2_rows'];A=['+'*16]+[''.join(c) for c in zip(*M)]
for i,row in enumerate(r['table3_lower_triangle'],1):
 for k,u in enumerate(row,1):assert A[u]==''.join('+' if x==y else '-' for x,y in zip(A[i],A[k]))
assert all(sum(x!=y for x,y in zip(a,b))==8 for a,b in combinations(M,2))
print('X12 X6',r['table3_lower_triangle'][11][5]);print(j()['gut']['variants'])
