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
B=set('ИЛЭ ЭСЭ ЛИЭ СЭЭ'.split())
M={g[:2]:t for t,g in m.items()}
assert len(M)==16
v=fig[0]
c=[[M.get((int(a),int(b))) for b in v['cols']] for a in v['rows']]
assert v['cells']==[['+' if t in B else '×' if t else '−' for t in row] for row in c]
assert sum(bool(t) for row in c for t in row)==8 and sum(t in B for row in c for t in row)==4
s=(root/'agent-researches/2026-09-28-tetrad-classification.md').read_text('utf8')
blocks=re.findall(r'T\d\d\.\d: ([А-Я, ]+)\.',s)
assert len(blocks)==140
solutions=set()
for a in range(1,255):
    images=[sum(1<<(x-1) for j,x in enumerate(g) if a>>j&1) for g in G]
    for b in range(1,255):solutions.add(sum(1<<j for j,v in enumerate(images) if v&b==v))
counts=[0,0,0]
for line in blocks:
    t=sum(1<<list(m).index(x) for x in line.split(', '))
    if t in solutions:counts[0]+=1;continue
    valid=[x for x in solutions if x&t==t]
    u=65535
    for x in valid:u&=x
    if u==t:
        assert any(x&y==t for x in valid for y in valid)
        counts[1]+=1
    else:
        assert u.bit_count()==8
        counts[2]+=1
assert counts==fig[1]['values']

print(here.name, 'OK')
