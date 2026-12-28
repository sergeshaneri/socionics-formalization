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
for j,(p,b) in enumerate([(7140,[1]),(4080,[1,2])]):
    A=union(p,b)
    assert [i for i,m in enumerate(M) if {m[k] for k in b}<=A]==bits(p)
    assert len(A)==mu(p,len(b))
    assert fig[0]['cells'][j]==[str(int(x in A)) for x in fig[0]['cols']]
    assert fig[1]['cells'][j]==[str(mu(p,k)) for k in range(1,9)]
assert len({tuple(x[:2]) for x in M})==16
