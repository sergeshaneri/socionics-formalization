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
counts=[0]*3
for bits in product(range(2),repeat=10):
    it=iter(bits); m=[[0]*4 for _ in range(4)]
    for i in range(4):
        for j in range(i+1):m[i][j]=m[j][i]=next(it)
    def image(x):return tuple(sum(a*b for a,b in zip(row,x))%2 for row in m)
    if len({image(x) for x in product(range(2),repeat=4)})<16:continue
    counts[0]+=1
    if m[3]!=[1,1,0,0]:continue
    counts[1]+=1
    if m[2]!=[0,0,1,0] or image((1,0,0,1))!=(0,0,0,1):continue
    counts[2]+=1;grid(0,m)
    X=[[int(row[i]<0) for i in (14,4,1,2)] for row in H]
    assert H==[[(-1)**sum(a*b for a,b in zip(image(x),y)) for y in X] for x in X]
assert counts==F[1]['values']==[448,32,1]
