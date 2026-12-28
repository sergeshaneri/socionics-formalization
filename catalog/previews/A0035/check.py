from pathlib import Path
import csv, json, hashlib, zipfile
from collections import Counter
here = Path(__file__).resolve().parent
root = here.parents[2]
files = {r['id']:root/r['source_files'][0]['path'] for r in json.loads((root/'catalog/registry.json').read_text(encoding='utf8'))['artifacts'] if r['source_files']}
z = zipfile.ZipFile(files['A0036'])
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
assert z.read(prefix+files['A0035'].name)==files['A0035'].read_bytes()
rows=[[c.strip(' *'+chr(92)) for c in l.strip().strip('|').split('|')] for l in z.read(prefix+'data/tables.md').decode().splitlines() if l.startswith('|')]
rows=[r for r in rows if r[0]]
def table(width):
    start=next(i for i,r in enumerate(rows) if len(r)==width and r[0]=='ИЛЭ')
    return dict((r[0],r[1:]) for r in rows[start:start+16])
bits={k:list(map(int,v)) for k,v in table(17).items()}
models=table(9)
p=[tuple(m.index(x)+1 for x in models['ИЛЭ']) for m in models.values()]
assert p==[tuple(r['images']) for r in data('data/permutations.json')]
G=range(16)
H={r['id']:set(r['elements']) for r in data('data/subgroups.json')}
def image(g,X):return {p[g][x-1] for x in X}
def mul(g,h):return p.index(tuple(p[g][x-1] for x in p[h]))
def prod(A,B):return {mul(g,h) for g in A for h in B}
def close(A):
    while not prod(A,A)<=A:A=A|prod(A,A)
    return A
def norm(Q):return {frozenset(x) for x in Q}
profiles=data('results/formula_profiles.json')
for r in profiles:
    S=set(r['pole']); kind=r['kind']
    assert len(S)==8 and any(S=={i for i,b in enumerate(bits.values()) if b[j]} for j in range(1,16))
    if kind in ('incidence','block'):
        X,F=r['X'],set(r['F'])
        assert S=={g for g in G if image(g,X)<=F}
        assert set(G)-S=={g for g in G if not image(g,X)&F}
        if kind=='incidence':
            U,V=H[r['L']],H[r['R']]
            assert U=={g for g in G if image(g,F)==F} and V=={g for g in G if image(g,X)==set(X)}
            assert prod(U,V)==S and len(U&V)==2 and close(S)==set(G)
            a,b,c=r['nonclosure_witness'];assert a in S and b in S and mul(a,b)==c and c not in S
    if kind=='matching':
        for g in G:assert norm(image(g,x) for x in r['matching'])==norm(r['matching_orbit'][r['matching_orbit'].index(r['matching']) ^ int(g not in S)])
    if kind=='cycle':
        B=list(map(set,r['blocks']))
        Q=[[B.index(image(g,x)) for x in B] for g in G]
        assert Q==r['quotient_permutations_0based'] and len(set(map(tuple,Q)))==8
        assert {g for g in G if Q[g]==Q[0]}==H['H09']
        for g in G:assert Q[g]==[(Q[g][0]+(1 if g in S else -1)*j)%4 for j in range(4)]
    if kind!='incidence':assert S==H[r['H']] and prod(S,S)==S
assert len({tuple(r['pole']) for r in profiles})==15
assert [r['nonclosure_witness'] for r in profiles if r['trait']=='Беспечность']==[[4,4,10]]
for r in data('results/coset_tetrad_links.json'):
    U,V=H[r['U']],H[r['V']]
    for side in r['poles']:
        for x in side['left_cosets_of_V']:
            assert set(x['elements'])==prod({x['elements'][0]},V)
        for x in side['right_cosets_of_U']:
            assert set(x['elements'])==prod(U,{x['elements'][0]})
print('15 poles, 16 models, 8 products')
assert Q[4]==[1,2,3,0] and Q[2]==[3,2,1,0]
assert p[4]==(8,5,6,7,4,1,2,3)
for g in G:
    for h in G:
        for r in profiles:
            f=r['character']
            delta=f[mul(g,h)]*f[g]*f[h]
            assert delta==(-1 if r['kind']=='incidence' and g not in H['H27'] and h not in H['H29'] else 1)
