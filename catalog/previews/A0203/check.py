from pathlib import Path
import csv, json, hashlib, zipfile
from collections import Counter
here = Path(__file__).resolve().parent
root = here.parents[2]
files = {r['id']:root/r['source_files'][0]['path'] for r in json.loads((root/'catalog/registry.json').read_text(encoding='utf8'))['artifacts'] if r['source_files']}
z = zipfile.ZipFile(files['A0034'])
assert z.testzip() is None
manifest = next(n for n in z.namelist() if n.endswith(('CHECKSUMS.json','MANIFEST.json')))
prefix = manifest.rpartition('/')[0] + ('/' if '/' in manifest else '')
def data(name): return json.loads(z.read(prefix+name))
m = json.loads(z.read(manifest))
assert set(z.namelist()) == {prefix+n for n in m}|{manifest}
for name, entry in m.items():
    raw = z.read(prefix+name)
    if isinstance(entry,dict):
        assert len(raw)==entry['bytes']
        entry=entry['sha256']
    assert hashlib.sha256(raw).hexdigest()==entry
assert z.read(prefix+files['A0033'].name)==files['A0033'].read_bytes()
rows=[[c.strip(' *'+chr(92)) for c in l.strip().strip('|').split('|')] for l in z.read(prefix+'data/tables.md').decode().splitlines() if l.startswith('|')]
rows=[r for r in rows if r[0]]
def table(width):
    start=next(i for i,r in enumerate(rows) if len(r)==width and r[0]=='ИЛЭ')
    return dict((r[0],r[1:]) for r in rows[start:start+16])
bits={k:list(map(int,v)) for k,v in table(17).items()}
models=table(9)
p=[tuple(m.index(x)+1 for x in models['ИЛЭ']) for m in models.values()]
assert p==[tuple(r['images']) for r in data('baseline-results/permutations.json')]
G=range(16)
H={r['id']:set(r['elements']) for r in data('baseline-results/subgroups.json')}
def image(g,X):return {p[g][x-1] for x in X}
def mul(g,h):return p.index(tuple(p[g][x-1] for x in p[h]))
def prod(A,B):return {mul(g,h) for g in A for h in B}
def close(A):
    while not prod(A,A)<=A:A=A|prod(A,A)
    return A
A=(1,3,5,7); P=(2,4,6,8)
def restrict(g,X):return tuple(p[g][x-1] for x in X)
assert [{g for g in H['H29'] if restrict(g,X)==X} for X in (A,P)]==[{0,12},{0,6}]
for r in data('results/nality_fiber_product.json')['rows']:
    u,v,w=r['coordinates']; g=mul(u,mul(6*v,12*w))
    assert g==r['relation_id'] and list(restrict(g,A))==r['on_first'] and list(restrict(g,P))==r['on_second']
for r in data('results/diagonal_D8.json'):
    for g in H[r['id']]:
        assert mul(g,1)==mul(1,g)
        for x in r['first']:assert p[1][x-1]==r['matching'][str(x)]
for h,X,Y,count in [('H29',A,P,4),('H30',(1,3,6,8),(2,4,5,7),8),('H33',(1,2,3,4),(5,6,7,8),8)]:
    assert all(len({restrict(g,B) for g in H[h]})==count for B in (X,Y))
    assert len({(restrict(g,X),restrict(g,Y)) for g in H[h]})==8
inv=[next(h for h in G if mul(g,h)==0) for g in G]
blocks=list(csv.DictReader(z.read(prefix+'results/all_140_tetrads.csv').decode().splitlines()))
assert len(blocks)==140
whole={}; local=[]
for r in blocks:
    n=int(r['number']); B={list(models).index(x) for x in r['types'].split('; ')}
    K=close(prod(B,{inv[g] for g in B}))
    assert K==H[r['H_B']]
    whole[n]=close(whole.get(n,set())|K)
    if n==12:local.append(r['H_B'])
assert local==['H16','H13','H13','H16'] and whole[12]==H['H29']
assert Counter(map(len,whole.values()))=={8:24,4:11}
for r in data('results/subgroup_incidence.json'):
    h=H[r['id']]
    assert sorted(n for n,K in whole.items() if K<=h)==r['whole_group_contained']
    assert sorted(n for n,K in whole.items() if K==h)==r['whole_group_exact']
print('140 tetrads, 35 closures, 3 joint images')
