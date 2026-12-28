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
D=data();assert G==D['multiplication_table_type_indices'] and P==D['permutations_0_based']
K=[2,12,6,8,3,13,7,9]; traces=[]
for g in S:
    R=[[sum(H[t][a]*H[G[inv[g]][t]][b] for t in S)/16 for b in S] for a in S]
    assert R==D['left_regular_matrices_trait_basis'][g]
    if g in [4,10]:grid(int(g==10),[[int(R[a][b]) for b in K] for a in K])
    for i in range(0,8,2):
        assert not any(R[a][b] for a in K[i:i+2] for b in S if b not in K[i:i+2])
    traces.append([R[a][a]+R[b][b] for a,b in zip(K[::2],K[1::2])])
a,b,c,d=zip(*traces)
assert a==b and c==d and a!=c and G[4][4]==10
assert all(sum(x*x for x in v)==16 for v in (a,b,c,d))
