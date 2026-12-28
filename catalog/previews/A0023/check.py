from pathlib import Path
import csv, json, zipfile
from collections import Counter
here = Path(__file__).resolve().parent
src = here.parents[2] / 'agent-researches'
fig = json.loads((here/'content.json').read_text('utf8'))['figures']
archive = zipfile.ZipFile(src / '2026-09-09_new-systems_invariants_computations.zip')
assert archive.testzip() is None
def text(name):
    return archive.read(next(p for p in archive.namelist() if Path(p).name == name)).decode('utf-8-sig')
def get(name):
    return json.loads(text(name + '.json'))
assert text('report.md').splitlines() == (src/'2026-09-09_new-systems_invariants.md').read_text('utf-8-sig').splitlines()
from itertools import combinations
enc=get('encoding')
idx=enc.get('type_index',enc.get('type_indices'))
rows={x.split()[0]:x.split()[2:] for x in text('models.txt').splitlines()}
M=[rows[idx[str(i)]] for i in range(16)]
def bits(p):return [i for i in range(16) if p>>i&1]
def union(p,b):return {M[i][j] for i in bits(p) for j in b}
def mu(p,k):return min(len(union(p,b)) for b in combinations(range(8),k))
parts=get('partitions')
P={p for r in parts for p in r['blocks']}
assert len(P)==602 and len(parts)==520
closed=set()
for p in P:
    A=[union(p,[k]) for k in range(8)]
    if [i for i,m in enumerate(M) if all(a in A[k] for k,a in enumerate(m))]==bits(p):closed.add(p)
for system in enc['systems']:
    for j,rank in enumerate([1,2,3]):
        B={p for r in parts if r['system']==system and r['rank']==rank for p in r['blocks']}
        assert [len(B),len(B&closed)]==[fig[0][k][j] for k in ('values','other')]
for file in ('all_unions','all_joint_extents'):
    keys=set()
    for line in text(file+'.csv').splitlines()[1:]:
        p,b,*v=map(int,line.split(','))
        assert p in P and 1<=b<=255
        keys.add((p,b))
        if b==3 and file=='all_joint_extents':assert v==[p]
        if b==3 and p==15420:assert v==([255,65535] if file=='all_unions' else [15420])
    assert len(keys)==153510
assert len({tuple(m[:2]) for m in M})==16
for i,a in enumerate(fig[1]['rows']):
    for j,b in enumerate(fig[1]['cols']):
        assert fig[1]['cells'][i][j]==next(('1' if k in bits(15420) else '0' for k,m in enumerate(M) if m[:2]==[a,b]),'·')
