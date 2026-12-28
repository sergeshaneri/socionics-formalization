from pathlib import Path
import json, zipfile, re
from itertools import combinations, product, permutations
here=Path(__file__).resolve().parent
src=here.parents[2]/'agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-11-06_permutation-groups-invariants.md'
fig=json.loads((here/'content.json').read_text('utf8'))['figures']
assert 'левыми сдвигами' in src.read_text('utf8')
assert fig[0]['mapping']==[(x+2)%4 for x in range(4)]
classes={}
for a,b,c in product(range(4),repeat=3):
    classes.setdefault(((b-a)%4,(c-a)%4),set()).add((a,b,c))
assert len(classes)==16
for (b,c),orbit in classes.items():
    assert orbit=={(a,(a+b)%4,(a+c)%4) for a in range(4)}
