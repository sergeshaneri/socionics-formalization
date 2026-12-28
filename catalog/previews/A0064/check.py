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
bad=[x for x in data('tm_formula_audit.json') if not x['source_matches']]
assert len(bad)==2
for n,x in enumerate(bad):
    A=set(x['aspect_set']); B=set(models[0])-A
    pairs=[x[k] for k in ('source_plus_pair','correct_plus_pair','correct_minus_pair')]
    rows=[]
    for i,m in enumerate(models):
        images=[{m[k-1] for k in pair} for pair in pairs]
        row=[int(u<=A) for u in images]; rows.append(row)
        v=H[inv[i]][(7,9)[n]]
        assert row==[0,int(v==1),int(v==-1)]
        assert (images[2]<=B)==(v==1) and (images[1]<=B)==(v==-1)
    grid(n,rows)
    assert list(map(sum,zip(*rows)))==[0,8,8]
