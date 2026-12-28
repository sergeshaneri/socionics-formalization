from pathlib import Path
import json, zipfile, re
from itertools import combinations, product, permutations
here=Path(__file__).resolve().parent
src=here.parents[2]/'agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-12-11_mathematical-socionics-verification.zip'
fig=json.loads((here/'content.json').read_text('utf8'))['figures']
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
for row,bits in enumerate(fig[0]['rows']):
    a,b,c=map(int,bits)
    H={x for x,(i,j,l) in C.items() if (a*i+b*j+c*l)%2==0}
    for col,m in enumerate('AV'):
        orbit={A[m][C[x]][0] for x in H}
        h,=[v for v in D['actions'][m]['index_two_subgroups'] if set(v['elements'])==H]
        assert sorted(orbit) in h['orbits'] and len(orbit)==int(fig[0]['cells'][row][col])
        if bits=='100':assert fig[1]['cells'][col]==[str(int(i in orbit)) for i in range(1,9)]
