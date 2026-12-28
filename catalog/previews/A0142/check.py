from pathlib import Path
from itertools import combinations, permutations, product
from collections import Counter
import json, zipfile
root=Path(__file__).resolve().parents[3]
def j(name='verification-results.json'):
    with zipfile.ZipFile(root / ARCHIVE) as f:
        return json.loads(f.read(name))
ARCHIVE='agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-11-20_mathematical-socionics-verification.zip'
s=j('central-sections-source.json');M=[sum((v<0)<<i for i,v in enumerate(row)) for row in s['table2_signs']]
assert set(M)=={m for m in range(0,256,2) if m.bit_count()==4}
T=[(x,y,z) for x,y,z in combinations(M,3) if all(a^b in M for a,b in combinations([x,y,z],2))]
H=[frozenset([0,x,y,z,x^y,x^z,y^z,x^y^z]) for x,y,z in T if x^y!=z]
U=[set(M[i-1] for i in r['sections'])|{0} for r in s['table3_groups']]
assert set(H)==set(map(frozenset,U)) and len(U)==30
for a,b in zip(U,j('verified-groups-30.json')):assert sorted(a)==b['binary_masks'] and all(x^y in a for x in a for y in a)
print(len(T),len(H),Counter(len(x&y)-1 for x,y in combinations(U,2)),sorted(U[0]))
