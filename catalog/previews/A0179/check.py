from pathlib import Path
import csv, json, zipfile, itertools
here = Path(__file__).resolve().parent
root = here.parents[2]
fig = json.loads((here/'content.json').read_text(encoding='utf8'))['figures']
registry = json.loads((root/'catalog/registry.json').read_text(encoding='utf8'))['artifacts']
def path(i):
    return root / next(r for r in registry if r['id']==f'A0{i}')['source_files'][0]['path']
def archive(i):
    z = zipfile.ZipFile(path(i))
    assert z.testzip() is None
    return z
def table(z, name):
    return list(csv.reader(z.read(name).decode('utf-8-sig').splitlines()))
z=archive(179)
assert z.read('output/'+path(121).name)==path(121).read_bytes()
j=json.loads(z.read('output/classification.json'))
n=j['types']; G=range(16)
rows=[[x.strip() for x in l.replace('\\','').replace('*','').split('|')[1:-1]] for l in z.read('project_sources/09-markdown-1-.md').decode().splitlines()]
models={r[0]:r[1:] for r in rows if len(r)==9 and r[0] in n}
p=[[models[t].index(x)+1 for x in models[n[0]]] for t in n]
assert p==j['position_permutations']
m=[[p.index([a[x-1] for x in b]) for b in p] for a in p]
assert m==j['multiplication_table']
K={x for x in G if p[x][0]==1}
assert K=={0,12}
sub={frozenset([0])}
for size in [2,4,8,16]:
    for t in itertools.combinations(range(1,16),size-1):
        h=frozenset((0,*t))
        if all(m[x][y] in h for x in h for y in h):sub.add(h)
assert len(sub)==len(j['records'])==35
for r in j['records']:
    h=frozenset(n.index(t) for t in r['subgroup']);assert h in sub
    blocks=[set(n.index(t) for t in b) for b in r['blocks']]
    assert len(blocks)*len(h)==16 and all({m[x][y] for y in h} in blocks for x in G)
    core={x for x in G if all({m[x][y] for y in b}==b for b in blocks)}
    assert len(core)==r['core_order'] and len(core)*r['block_action_order']==16
for f,t in zip(fig,['СЭИ','ЭСЭ']):
    bs=[{n.index(x) for x in s.split(' · ')} for s in f['labels']]
    assert bs[0]=={0,n.index(t)}
    assert all({m[n.index(t)][x] for x in b}==bs[k] for b,k in zip(bs,f['mapping']))
    assert all({m[x][y] for y in bs[0]} in bs for x in G)
