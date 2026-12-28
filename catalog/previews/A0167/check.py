from pathlib import Path
import json, zipfile, re
from itertools import combinations, product, permutations
here=Path(__file__).resolve().parent
src=here.parents[2]/'agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-12-11_permutation-groups-invariants.md'
fig=json.loads((here/'content.json').read_text('utf8'))['figures']
assert 'стабилизатора' in src.read_text('utf8')
X=range(4)
assert fig[0]['mapping']==[(x+1)%4 for x in X]
for n,K in [(4,[0]),(2,[0,2])]:
    assert [g for g in X if all((x+g)%n==x%n for x in X)]==K
