from pathlib import Path
import csv, json, zipfile
from collections import Counter
here = Path(__file__).resolve().parent
src = here.parents[2] / 'agent-researches'
fig = json.loads((here/'content.json').read_text('utf8'))['figures']
r = src/'2026-09-09_fractal-generator-enumeration'/'results'
def get(name):
    return json.loads((r/(name+'.json')).read_text('utf8'))
w = get('global_formula_compatibility')['successes']
assert len(w)==12
orders=get('aspect_bases')[0]['orders']
assert [orders[0][k] for k in fig[0]['mapping']]==orders[1]
assert fig[0]['labels']==orders[0]
n=p=t=0
with (r/'outcomes.csv').open(encoding='utf-8-sig') as f:
    for row in csv.DictReader(f):
        a,b=[int(row[k],16) for k in ('first_alignment_c_mask','full_identity_c_mask')]
        assert b & ~a == 0 and a.bit_length()<=168
        n+=1
        p+=a.bit_count()
        t+=b.bit_count()
assert n==322560 and [n*168,p,t,len(w)]==[int(x[1]) for x in fig[1]['rows']]
assert any(x['first_type']=='СЭИ' and x['aspect_order']==orders[1] for x in w)
