from pathlib import Path
import json, zipfile, re
from itertools import combinations, product, permutations
here=Path(__file__).resolve().parent
src=here.parents[2]/'agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-12-04_mathematical-socionics-verification.zip'
fig=json.loads((here/'content.json').read_text('utf8'))['figures']
with zipfile.ZipFile(src) as z:
    assert z.testzip() is None
    I=json.loads(z.read('source-inputs.json'))
    D=json.loads(z.read('verification-results.json'))
R=I['reconstruction']; V=R['prism_vertices_in_function_order']
def action(M):return tuple(V.index([sum(a*b for a,b in zip(row,v)) for row in M]) for v in V)
def mul(a,b):return tuple(a[i] for i in b)
s,k,d=[action(R[t]) for t in 'skd']; z=mul(s,s); e=tuple(range(8))
assert z==action(D['super_ego_matrix'])==tuple(fig[1]['mapping'])
def closure(gens):
    H={e}
    while True:
        T=H|{mul(a,b) for a in H for b in gens}
        if T==H:return H
        H=T
for i,gens in enumerate([(z,k,d),(z,mul(s,k),d),(s,k,d)]):
    H=closure(gens); T=list(combinations(H-{e},3)); B=[t for t in T if closure(t)==H]
    v=[len(T),len(B),sum(z in t for t in B)]
    assert v==list((D['D2h_basis_counts']+[D['full_G']])[i].values())
    assert v[1:]==[fig[0][key][i] for key in ('values','other')]
