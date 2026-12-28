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
H=close([m[t] for t in ['СЭИ','СЛЭ','СЭЭ']])
assert len(H)==8
for i,t in enumerate(['ИЭЭ','СЛЭ']):
    O={g[i] for g in H}
    assert O==set(range(i+1,9,2))
    assert {g for g in H if all(g[j-1]==j for j in O)}=={G[0],m[t]}
    assert fig[i]['mapping']==[x-1 for x in m[t]]

print(here.name, 'OK')
