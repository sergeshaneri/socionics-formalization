from pathlib import Path
import csv, json, zipfile
from collections import Counter
here = Path(__file__).resolve().parent
src = here.parents[2] / 'agent-researches'
fig = json.loads((here/'content.json').read_text('utf8'))['figures']
archive = zipfile.ZipFile(src / '2026-09-09_model-a_automorphisms_orbits_computations.zip')
assert archive.testzip() is None
def text(name):
    return archive.read(next(p for p in archive.namelist() if Path(p).name == name)).decode('utf-8-sig')
def get(name):
    return json.loads(text(name + '.json'))
assert text('REPORT.md').splitlines() == (src/'2026-09-09_model-a_automorphisms_orbits.md').read_text('utf-8-sig').splitlines()
names=[x['type'] for x in csv.DictReader(text('model_coordinates.csv').splitlines())]
rows={x.split()[0]:x.split()[2:] for x in text('models.txt').splitlines()}
M=[[rows['ИЛЭ'].index(a) for a in rows[n]] for n in names]
T=get('table_automorphisms1024')
for t in T:
    assert all(M[t['pi'][x]][t['alpha'][j]]==t['beta'][M[x][j]] for x in range(16) for j in range(8))
assert Counter(Counter(tuple(t['pi']) for t in T).values())=={4:256}
S={tuple(v['functions']):v['label'] for v in get('systems24')}
def move(f,p):
    m=sum(1<<j for i,j in enumerate(p) if f>>i&1)
    return m^65535 if m&1 else m
def orbits(actions):
    return {frozenset(S[tuple(sorted(move(f,p) for f in system))] for p in actions) for system in S}
levels=get('equivalence_levels')
assert fig[0]['mapping']==T[104]['pi'] and fig[0]['labels']==names
assert dict((k,S[tuple(sorted(move(f,T[104]['pi']) for f in v))]) for v,k in S.items())['D01']=='D04'
o=orbits({tuple(t['pi']) for t in T})
assert o==set(map(frozenset,levels['full']['system_orbits']))
assert fig[1]['values']==[len(next(v for v in o if k in v)) for k in fig[1]['labels']]
