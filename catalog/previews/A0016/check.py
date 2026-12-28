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
assert fig[0]['cells']==[[str(x^y) for y in range(4)] for x in [0,12]]
for j in (0,68):
    case=get(f'cases/{j}_0_0')
    assert case['actual_functions_in_aspect_order']==case['reference_function_order']
    assert case['global_transported_formula_compatibility']==(j==0)
for i,key in enumerate([(0,0),(68,0),(68,2)]):
    assert fig[1]['cells'][i]==[str(int(any((a['b_id'],a['c_id'],a['z'])==(*key,k) for a in w))) for k in range(16)]
