from pathlib import Path
from itertools import combinations, permutations, product
from collections import Counter
import json, zipfile
root=Path(__file__).resolve().parents[3]
def j(name='verification-results.json'):
    with zipfile.ZipFile(root / ARCHIVE) as f:
        return json.loads(f.read(name))
ARCHIVE='agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-10-23_mathematical-socionics-verification.zip'
M=[tuple(r['bits']) for r in j('source_matrix.json')['rows']]
for A in (M,list(zip(*M))):
 assert len(set(A))==16 and all(sum(x!=y for x,y in zip(a,b))==8 for a,b in combinations(A,2))
 assert all(tuple(int(x==y) for x,y in zip(a,b)) in A for a in A for b in A)
for key in ('dual','superego','extinguishment'):
 print(key,j()[key+'_pair_quotient'])
print('XNOR 512, orthogonal pairs 240')
