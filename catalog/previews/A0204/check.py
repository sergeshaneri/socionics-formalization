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
B=set('ИЛЭ ЭИЭ СЭЭ ЛСЭ'.split())
M={g[:2]:t for t,g in m.items()}
assert len(M)==16
v=fig[0]
c=[[M.get((int(a),int(b))) for b in v['cols']] for a in v['rows']]
assert v['cells']==[['+' if t in B else '×' if t else '−' for t in row] for row in c]
assert sum(bool(t) for row in c for t in row)==8 and sum(t in B for row in c for t in row)==4
from itertools import permutations
v=fig[1]['labels']
assert [mul(m['ЭИЭ'],m[t]) for t in v]==[m[t] for t in v[1:]+v[:1]]
s=(root/'agent-researches/2026-09-28-tetrad-classification.md').read_text('utf8')
blocks=re.findall(r'T\d\d\.\d: ([А-Я, ]+)\.',s)
parts=[frozenset(frozenset(m[t] for t in l.split(', ')) for l in blocks[i:i+4]) for i in range(0,140,4)]
N=[]
for p in permutations(range(1,9)):
    inv=tuple(p.index(j)+1 for j in range(1,9))
    if all(mul(p,mul(g,inv)) in G for g in G):N.append((p,inv))
assert len(N)==64
seen=set()
for i,n in zip([8,10,12,22,1,9,2,5,7,27],fig[2]['values'],strict=True):
    orbit={frozenset(frozenset(mul(mul(a,p),mul(g,q)) for g in b) for b in parts[i-1]) for a in G for p,q in N}
    assert len(orbit)==n and not seen&orbit
    if i==5:assert parts[25] in orbit
    seen.update(orbit)
assert seen==set(parts)

print(here.name, 'OK')
