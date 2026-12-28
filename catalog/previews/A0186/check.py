from pathlib import Path
import json, zipfile, re
from itertools import combinations, product, permutations
here=Path(__file__).resolve().parent
src=here.parents[2]/'agent-researches/vospolnenie_issledovaniy_2026-12-13/mathematical-socionics-publications-registry.md'
fig=json.loads((here/'content.json').read_text('utf8'))['figures']
from datetime import date
lines=src.read_text('utf8').splitlines()
rows={x.split('|')[1].strip():x for x in lines if x.startswith(('| R0','| Q0'))}
assert set(rows)=={f'R{i:03}' for i in range(1,25)}|{f'Q{i:03}' for i in range(5,20) if i!=11}
for name,*dates in fig[0]['rows']:
    line=rows[name[-4:]]
    for d in dates:assert '-'.join(reversed(d.split('.'))) in line
assert 'Q011' in rows['R023'] and 'Q011' in lines[128]
