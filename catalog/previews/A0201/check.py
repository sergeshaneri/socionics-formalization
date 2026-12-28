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
v=[G[j] for j in [0,1,12,13,6,7,10,11]]
a,b=set(v[:4]),set(v[:2]+v[4:6])
assert close(a)==a and close(b)==b
assert fig[0]['cells']==[[str(int(g in s)) for g in v] for s in (a,b,close(a|b))]
assert mul(G[12],G[6])==G[10]==mul(G[5],G[5])
x=list(map(int,fig[1]['labels']))
assert [G[5][j-1] for j in x]==x[1:]+x[:1]
assert len(close([G[j] for j in [0,5,9,12]]))==8

print(here.name, 'OK')
