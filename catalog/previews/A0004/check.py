from pathlib import Path
import json, zipfile, hashlib, struct
folder = Path(__file__).resolve().parent
root = folder.parents[2]
files = {x['id']: root/x['source_files'][0]['path'] for x in json.loads((root/'catalog/registry.json').read_text(encoding='utf8'))['artifacts'] if x['source_files']}
fig = json.loads((folder/'content.json').read_text(encoding='utf8'))['figures']
base = 'tencer-minaev-audit/'
doc = files['A0004'].read_text(encoding='utf8')
rows = doc.split('## Приложение B.')[1].split('## Приложение C.')[0].splitlines()[4:20]
M = {t: a for t,*a in (s.strip('|').replace(' ','').split('|') for s in rows)}
assert len(M)==16 and all(len(set(a))==8 for a in M.values())
from itertools import combinations
T = list(M)
theta = M['ИЛЭ'].index
inv = [T.index(next(u for u in T if all(M[u][theta(a)]==M['ИЛЭ'][j] for j,a in enumerate(M[t])))) for t in T]
assert fig[0]['labels']==fig[0]['targets']==T and inv==fig[0]['mapping']
with zipfile.ZipFile(files['A0198']) as z:
    data=json.loads(z.read(base+'inputs.json'))
assert data['models']==M and z.filename
R=data['traits']
assert all((M[t][0] in ('ЧИ','БС','ЧЛ','БЭ'))==R[T[inv[i]]][2] for i,t in enumerate(T))
for d in range(1,4):
    parts=set()
    for js in combinations(range(1,16),d):
        blocks={}
        for i,t in enumerate(T): blocks.setdefault(tuple(R[t][j] for j in js),set()).add(i)
        if len(blocks)==2**d: parts.add(frozenset(map(frozenset,blocks.values())))
    tm={frozenset(frozenset(inv[i] for i in b) for b in p) for p in parts}
    shared=set.union(*map(set,parts)) & set.union(*map(set,tm))
    assert len(parts)==fig[1]['values'][d-1] and len(tm & parts)==fig[1]['other'][d-1]
    assert len(shared)==[14,76,120][d-1]
