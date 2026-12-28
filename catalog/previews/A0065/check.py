from pathlib import Path
from zipfile import ZipFile
import json, csv, re
from itertools import product
here = Path(__file__).resolve().parent
F = json.loads((here/'content.json').read_text('utf8'))['figures']
z = ZipFile(here.parents[2]/'agent-researches'/'2026-10-02_superego-cocycle-computations.zip')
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
X=[[int(h[k]<0) for k in (14,4,1,2)] for h in H]
for i,j in product(S,repeat=2):
    row=[a^b for a,b in zip(X[i],X[j])];row[3]^=X[i][1]*X[j][0]
    assert row==X[G[i][j]]
B=[[((u>>1)&1)*(v>>2) for v in range(8)] for u in range(8)]
A=[[B[i][j]^B[j][i] for j in range(8)] for i in range(8)]
grid(0,B);grid(1,A)
for u,v,b,a in list(csv.reader(read('cocycle.csv').splitlines()))[1:]:
    i,j=int(u,2),int(v,2);assert (B[i][j],A[i][j])==(int(b),int(a))
for u,v,w in product(range(8),repeat=3):assert B[u][v]^B[u^v][w]==B[v][w]^B[u][v^w]
