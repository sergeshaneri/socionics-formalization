from pathlib import Path
from zipfile import ZipFile
import json, csv, re
from itertools import product
here = Path(__file__).resolve().parent
F = json.loads((here/'content.json').read_text('utf8'))['figures']
z = ZipFile(here.parents[2]/'agent-researches'/'pc-rz-additional-tacts.zip')
assert z.testzip() is None
def read(s):
    name, = [x for x in z.namelist() if x.endswith(s)]
    return z.read(name).decode('utf-8-sig')
def data(s='results.json'): return json.loads(read(s))
def grid(n, rows):
    assert F[n]['cells']==[[str(x).replace('-1','−1') for x in row] for row in rows]
T = 'ИЛЭ СЭИ ЭСЭ ЛИИ ЭИЭ ЛСИ СЛЭ ИЭИ ЛИЭ ЭСИ СЭЭ ИЛИ ИЭЭ СЛИ ЛСЭ ЭИИ'.split()
models, H = [], []
for line in read('source-tables.md').splitlines():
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
from collections import Counter
A=[set(x.split()) for x in ('ЧИ БС','ЧЭ БЛ','ЧС БИ','ЧЛ БЭ')]
counts=Counter();D=data();assert len(D)==16
for i,m in enumerate(models):
    blocks=[{m[k],m[k+4]} for k in range(4)]
    q=[blocks.index(x) for x in A];e=H[i][10];k=q[0]
    assert q==[(k+e*j)%4 for j in range(4)]
    assert D[i]==dict(type=T[i],pole='процесс' if e==1 else 'результат',k=k,epsilon=e,q=q)
    counts[k,e]+=1
assert len(counts)==8 and set(counts.values())=={2}
assert [x['mapping'] for x in F]==[D[0]['q'],D[12]['q']]
