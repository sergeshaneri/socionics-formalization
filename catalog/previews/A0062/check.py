from pathlib import Path
from zipfile import ZipFile
import json, csv, re
from itertools import product
here = Path(__file__).resolve().parent
F = json.loads((here/'content.json').read_text('utf8'))['figures']
z = ZipFile(here.parents[2]/'agent-researches'/'2026-10-02_hadamard-layouts-computations.zip')
assert z.testzip() is None
def read(s):
    name, = [x for x in z.namelist() if x.endswith(s)]
    return z.read(name).decode('utf-8-sig')
def data(s='results.json'): return json.loads(read(s))
def grid(n, rows):
    assert F[n]['cells']==[[str(x).replace('-1','−1') for x in row] for row in rows]
T = 'ИЛЭ СЭИ ЭСЭ ЛИИ ЭИЭ ЛСИ СЛЭ ИЭИ ЛИЭ ЭСИ СЭЭ ИЛИ ИЭЭ СЛИ ЛСЭ ЭИИ'.split()
models, H = [], []
for line in read('09-markdown-1-.md').splitlines():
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
d=data('minaev_reordering.json')
assert inv==d['row_permutation']==d['column_permutation']
ix=[i for i in S if inv[i]!=i]
assert [T[i] for i in ix]==F[0]['labels']==F[0]['targets']
assert F[0]['mapping']==[ix.index(inv[i]) for i in ix]
B=[[H[inv[i]][inv[j]] for j in S] for i in S]
assert B==next(x['H'] for x in data('sixteen_systems.json') if x['h']==[1,0,0,0])
grid(1,B)
for i in S:
    assert B[i][i]==H[i][15] and B[i][10]==H[i][10]
    for j in S:
        assert B[i][j]==B[j][i] and sum(a*b for a,b in zip(B[i],B[j]))==16*(i==j)
