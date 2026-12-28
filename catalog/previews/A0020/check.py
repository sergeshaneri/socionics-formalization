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
for name,count in zip(fig[0]['labels'],fig[0]['values']):
    poles=[p for r in parts if r['system']==name and r['rank']==1 for p in r['blocks']]
    assert len(poles)==30 and sum(mu(p,2)<=4 for p in poles)==count
T=get('table_automorphisms1024')
S={x['label']:set(x['functions']) for x in get('systems24')}
def move(p,t):return sum(1<<t['pi'][i] for i in bits(p))
def image(t):return {m^65535 if m&1 else m for m in (move(p,t) for p in S['B1_2'])}
assert image(T[1])==S['B1_4'] and move(4080,T[1])==13260
assert not any(move(4080,t)==13260 and image(t)==S['B1_2'] for t in T)
assert fig[1]['labels']==[idx[str(i)] for i in bits(4080)]
assert fig[1]['targets']==[idx[str(i)] for i in bits(13260)]
assert fig[1]['mapping']==[bits(13260).index(T[1]['pi'][i]) for i in bits(4080)]
