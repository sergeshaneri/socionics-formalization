from pathlib import Path
import json, zipfile, re
from itertools import combinations, product, permutations
here=Path(__file__).resolve().parent
src=here.parents[2]/'agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-12-04_mathematical-socionics-review.md'
fig=json.loads((here/'content.json').read_text('utf8'))['figures']
src=src.with_name('2026-12-04_mathematical-socionics-verification.zip')
with zipfile.ZipFile(src) as z:
    assert z.testzip() is None
    I=json.loads(z.read('source-inputs.json'))
    D=json.loads(z.read('verification-results.json'))
R=I['reconstruction'];V=list(map(tuple,R['prism_vertices_in_function_order']));W=list(map(tuple,R['bipyramid_vertices']))
def face(v):
    x,y,h=v
    return {(2*x,0,0),(0,2*y,0),(0,0,h//2)}
for v in V:
    for w in W:
        d=sum(a*b for a,b in zip(v,w));assert d<=2 and (d==2)==(w in face(v))
def apply(word,v):
    for t in word:v=tuple(sum(a*b for a,b in zip(row,v)) for row in R[t])
    return v
G=set()
for i,j,l in product(range(4),range(2),range(2)):
    word='d'*l+'k'*j+'s'*i
    for v in V:assert face(apply(word,v))=={apply(word,w) for w in face(v)}
    G.add(tuple(V.index(apply(word,v)) for v in V))
assert len(G)==16
s=[V.index(apply('s',v)) for v in V];assert s==fig[1]['mapping']
B={0,3,4,7};assert B&{s[i] for i in B}=={0,4}
assert sum({g[i] for i in B}==B for g in G)==4
