from pathlib import Path
import csv, json, zipfile
from collections import Counter
here = Path(__file__).resolve().parent
src = here.parents[2] / 'agent-researches'
fig = json.loads((here/'content.json').read_text('utf8'))['figures']
archive = zipfile.ZipFile(src / '2026-09-09_new-systems_invariant-completeness_computations.zip')
assert archive.testzip() is None
def text(name):
    return archive.read(next(p for p in archive.namelist() if Path(p).name == name)).decode('utf-8-sig')
def get(name):
    return json.loads(text(name + '.json'))
assert text('report.md').splitlines() == (src/'2026-09-09_new-systems_invariant-completeness.md').read_text('utf-8-sig').splitlines()
from itertools import combinations
enc=get('encoding')
idx=enc.get('type_index',enc.get('type_indices'))
rows={x.split()[0]:x.split()[2:] for x in text('models.txt').splitlines()}
M=[rows[idx[str(i)]] for i in range(16)]
def bits(p):return [i for i in range(16) if p>>i&1]
def union(p,b):return {M[i][j] for i in bits(p) for j in b}
def mu(p,k):return min(len(union(p,b)) for b in combinations(range(8),k))
parts=get('partitions')
blocks=get('blocks')
for row,p in enumerate([15420,26985]):
    assert fig[0]['cells'][row]==[str(p>>i&1) for i in range(16)]
    assert all(len(union(p,[j]))==8 for j in range(8))
    assert blocks[str(p)]['function_subset_unions']==[0]+[255]*255
    h=Counter()
    for i in bits(p):
        for j in bits(p):
            if i==j:continue
            g=[M[i].index(a) for a in M[j]]
            h[2 if all(g[g[k]]==k for k in range(8)) else 4]+=1
            assert all(g[k]!=k and g[g[g[g[k]]]]==k for k in range(8))
    assert [h[2],h[4]]==blocks[str(p)]['cycle_histogram'][2:]==fig[1][['values','other'][row]]
assert len(get('classification')['unmarked']['8']['all_combinations'])==63
