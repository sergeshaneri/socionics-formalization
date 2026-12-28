from pathlib import Path
from zipfile import ZipFile
import json, csv, re
from itertools import product
here = Path(__file__).resolve().parent
F = json.loads((here/'content.json').read_text('utf8'))['figures']
z = ZipFile(here.parents[2]/'agent-researches'/'2026-10-27_harmonic_analysis_socionics.zip')
assert z.testzip() is None
def read(s):
    name, = [x for x in z.namelist() if x.endswith(s)]
    return z.read(name).decode('utf-8-sig')
def data(s='results.json'): return json.loads(read(s))
def grid(n, rows):
    assert F[n]['cells']==[[str(x).replace('-1','−1') for x in row] for row in rows]
T = 'ИЛЭ СЭИ ЭСЭ ЛИИ ЭИЭ ЛСИ СЛЭ ИЭИ ЛИЭ ЭСИ СЭЭ ИЛИ ИЭЭ СЛИ ЛСЭ ЭИИ'.split()
models, H = [], []
for line in read('source_tables.md').splitlines():
    row = re.findall('[А-ЯЁ]+|[01]',line)
    if row and row[0] in T and len(row) in (9,17):
        out = models if len(row)==9 else H
        assert row[0]==T[len(out)]
        out.append(row[1:] if out is models else [2*int(v)-1 for v in row[1:]])
assert len(models)==len(H)==16
S=range(16)
P=[[m.index(x) for x in models[0]] for m in models]
G=[[P.index([a[x] for x in b]) for b in P] for a in P]
inv=[row.index(0) for row in G]
from fractions import Fraction
D=data();basis={}
for i,j in product(range(8),repeat=2):
    v=[Fraction(p[j]==i) for p in P];assert sum(v)==2
    for k in (4,5,10,11):assert sum(v[t]*H[t][k] for t in S)==0
    for a,b in basis.items():v=[x-v[a]*y for x,y in zip(v,b)]
    if any(v):
        a=next(i for i in S if v[i]);basis[a]=[x/v[a] for x in v]
assert len(basis)==12==D['dimension_of_matrix_coefficient_space_8_point_representation']
grid(0,[[0]*8 for i in range(8)])
grid(1,[[h[i] for i in [3,7,4,2,8,10]] for h in H])
for h in H:
    for a,b,k in [(3,7,4),(2,7,5),(2,8,10),(2,9,11)]:assert h[a]*h[b]==h[k]
