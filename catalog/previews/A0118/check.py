from pathlib import Path
import re,json
from itertools import product
here=Path(__file__).resolve().parent
root=here.parents[2]
fig=json.loads((here/'content.json').read_text('utf8'))['figures']
def models(s):
    d={}
    for l in s.splitlines():
        v=re.findall('[А-Я]{2,3}',l)
        if len(v)==9 and len(v[0])==3 and all(len(a)==2 for a in v[1:]):d[v[0]]=v[1:]
    assert len(d)==16
    return {t:tuple(v.index(a)+1 for a in d['ИЛЭ']) for t,v in d.items()}
m=models((root/'sources/primary/markdown таблицы.md').read_text('utf8'))
G=list(m.values())
def mul(a,b):return tuple(a[i-1] for i in b)
assert len(set(G))==16 and all(mul(a,b) in G for a,b in product(G,repeat=2))
def close(s):
    s=set(s)
    while True:
        u=s|{mul(a,b) for a,b in product(s,repeat=2)}
        if u==s:return u
        s=u
from zipfile import ZipFile
from hashlib import sha256
z=ZipFile(root/'agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-24-subgroup-actions.zip')
assert z.testzip() is None
def get(k):return z.read(''+k)
def obj(k):return json.loads(get(k))
h=obj('CHECKSUMS.json')
assert len(h)+1==len(z.namelist())
assert all(sha256(get(n)).hexdigest()==s for n,s in h.items())
assert models(get('data/tables.md').decode('utf8'))==m
assert [tuple(r['images']) for r in obj('results/permutations.json')]==G
D={r['id']:frozenset(G[j] for j in r['elements']) for r in obj('results/subgroups.json')}
q=[frozenset([G[0]])]
for s in q:
    for g in set(G)-s:
        u=frozenset(close(s|{g}))
        if u not in q:q.append(u)
assert set(q)==set(D.values()) and len(q)==35
assert fig[1]['values']==[sum(len(s)==n for s in q) for n in [1,2,4,8,16]]
assert fig[0]['cells']==[[str(sum(g[0]==j for g in D[k])) for j in range(1,9)] for k in fig[0]['rows']]

print(here.name, 'OK')
