from pathlib import Path
import json, zipfile, re
from itertools import combinations, product, permutations
here=Path(__file__).resolve().parent
src=here.parents[2]/'agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-12-11_mathematical-socionics-review.md'
fig=json.loads((here/'content.json').read_text('utf8'))['figures']
src=src.with_name('2026-12-11_mathematical-socionics-verification.zip')
with zipfile.ZipFile(src) as z:
    assert z.testzip() is None
    I=json.loads(z.read('source-inputs.json'))
    D=json.loads(z.read('verification-results.json'))
C={k:tuple(v) for k,v in I['operator_coordinates'].items()}
def mul(g,h):
    i,j,l=g; a,b,c=h
    return ((i+(-1)**j*a)%4,j^b,l^c)
A={}
for name,t in zip('AV','km'):
    F=[{C[x] for x in pair} for pair in I['source']['fibres_'+name]]
    assert all({mul(x,C[t]) for x in f}==f for f in F)
    A[name]={g:[F.index({mul(g,x) for x in f})+1 for f in F] for g in C.values()}
    assert all(A[name][g]==D['actions'][name]['permutations'][x] for x,g in C.items())
for n,m in enumerate('AV'):
    assert fig[n]['mapping']==[x-1 for x in A[m][C['k']]]
for i,j,l in C.values():assert A['A'][i,j,l]==A['V'][(j-i)%4,j,l]
