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
z=ZipFile(root/'agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-24-d8xc2-actions.zip')
assert z.testzip() is None
def get(k):return z.read(''+k)
def obj(k):return json.loads(get(k))
h=obj('sources-manifest.json')
assert len(h)==9
for n,r in h.items():
    v=get('sources/'+n)
    assert len(v)==r['bytes'] and sha256(v).hexdigest()==r['sha256']
assert models(get('sources/03-markdown-.md').decode('utf8'))==m
assert get('2026-09-24-d8xc2-actions-plan.md')==(root/'agent-researches/2026-09-24-d8xc2-actions-plan.md').read_bytes()
g=m['ЭИЭ']
assert fig[0]['mapping']==[x-1 for x in g]
for v in [fig[1]['labels'],list('2547')]:assert [str(g[int(x)-1]) for x in v]==v[1:]+v[:1]

print(here.name, 'OK')
