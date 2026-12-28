from pathlib import Path
from itertools import combinations, permutations, product
from collections import Counter
import json, zipfile
root=Path(__file__).resolve().parents[3]
def j(name='verification-results.json'):
    with zipfile.ZipFile(root / ARCHIVE) as f:
        return json.loads(f.read(name))
ARCHIVE='agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-11-27_mathematical-socionics-verification.zip'
I=tuple(range(8))
def mul(x,y):return tuple(x[i] for i in y)
s=(1,2,3,0,5,6,7,4);d=(4,5,6,7,0,1,2,3);k=(0,3,2,1,4,7,6,5)
z=mul(s,s);c=mul(z,d);m=mul(s,k)
F=[mul(mul(z if i&8 else I,c if i&4 else I),mul(k if i&2 else I,m if i&1 else I)) for i in range(16)]
def op(i,t):return i^t^((i&1)*(t&2)*4)
assert len(set(F))==16 and all(mul(x,y)==F[op(i,t)] for i,x in enumerate(F) for t,y in enumerate(F))
H={frozenset((0,*b)) for b in combinations(range(1,16),3) if all(op(x,y) in (0,*b) for x in b for y in b)}
U=[frozenset((0,*b)) for b in j('source_inputs.json')['R022']['table2_nonidentity_subgroups']]
assert H==set(U) and len(H)==15
print('normal',[i for i,h in enumerate(U,1) if all({op(x,y) for y in h}=={op(y,x) for y in h} for x in range(16))]);print('cyclic',[i for i,h in enumerate(U,1) if any(op(x,x) for x in h)])
