from pathlib import Path
from itertools import combinations, product
from collections import Counter
import re, json, xml.etree.ElementTree as ET
D=Path(__file__).resolve().parent
root=D.parents[2]
rows=(root/'sources/primary/markdown таблицы.md').read_text(encoding='utf8').splitlines()
M={}; T={}
for row in rows[:43]:
    a=re.findall('[А-Я]{2,3}|[01]',row)
    if len(a)==9 and len(a[0])==3 and len(a[1])==2: M[a[0]]=a[1:]
    if len(a)==17 and a[1]=='1': T[a[0]]=[1-int(i) for i in a[1:]]
X=range(16)
name={sum(b[i-1]<<k for k,i in enumerate([2,15,5,3])):t for t,b in T.items()}
assert set(name)==set(X) and len(M)==16
G={x:tuple(M[name[x]].index(i) for i in M['ИЛЭ']) for x in X}
def mul(x,y):return x^y^(8 if x&4 and y&2 else 0)
def bit(a,x):return (a&x).bit_count()%2
cols=[0,1,8,9,4,5,12,13,14,15,6,7,10,11,2,3]
assert all(T[name[x]]==[bit(a,x) for a in cols] for x in X)
assert all(G[mul(x,y)]==tuple(G[x][i] for i in G[y]) for x,y in product(X,repeat=2))
A=range(1,16)
lines={frozenset((u,v,u^v)) for u,v in combinations(A,2)}
planes={frozenset(a for a in A if not bit(a,x)) for x in A}
H=set(range(1,8)); L={1,2,3}
assert Counter((len(l&H),len(l&L)) for l in lines)=={(3,3):1,(3,1):6,(1,1):12,(1,0):16}
for spaces,expected in zip([{frozenset([a]) for a in A},lines,planes],[(15,7,7,7,7),(35,11,11,7,15),(15,7,7,3,11)]):
    left=set();right=set();sub=set()
    for w in spaces:
        K={x for x in X if not any(bit(a,x) for a in w)}
        blocks={frozenset(x^k for k in K) for x in X}
        if all(mul(x,y) in K for x,y in product(K,repeat=2)):sub.add(w)
        for side,fix,p in [(0,left,2),(1,right,4)]:
            if all(frozenset(mul(x,h) if side else mul(h,x) for x in b) in blocks for b in blocks for h in X):fix.add(w)
            assert (w in fix)==({a^p if a&8 else a for a in w}==w)
    assert sub==left|right
    counts=tuple(map(len,[spaces,left,right,left&right,sub]));print(counts);assert counts==expected
parts={frozenset([frozenset(b),frozenset(set(range(8))-set(b))]) for b in combinations(range(8),4)}
orbits={frozenset(frozenset(frozenset(g[i] for i in b) for b in q) for g in G.values()) for q in parts}
assert sorted(map(len,orbits))==[1,1,1,2,2,4,4,4,8,8]
f,g=[ET.parse(D/f'figure-{i}.svg') for i in (1,2)]
rect={(int(t.get('x')),int(t.get('y'))):t.get('fill') for t in f.findall('{*}rect') if t.get('width')=='32'}
labels={(int(t.get('x')),int(t.get('y'))):t.text for t in g.findall('{*}text')}
for i,t in enumerate(f.findall('{*}polygon')[:16]):
    r,j=divmod(i,4); e,n=r%2,j%2
    x,y=32+j*64,65+r*64
    assert list(map(int,re.findall('[0-9]+',t.get('points'))))==[x+64*(1-n),y+64*(1-e),x+64*n,y+64*(1-e),x+64*(1-n),y+64*e]
    code=e+2*n+4*(r//2)+8*(j//2)
    for k in range(3):assert (rect[356+k*158+j*32,129+r*32]=='#82DFEC')==bit(k+1,code)
    assert labels[485+j*81,130+r*79]==name[code] and labels[485+j*81,158+r*79]==f'{e}{n}'
assert len(rect)==48 and len(f.findall('{*}polygon'))==20
P={i:(int(t.get('cx')),int(t.get('cy'))) for i,t in zip([4,1,2,5,6,3,7],g.findall('{*}circle')[1:])}
triples=set()
for t in g.findall('{*}line')[:6]:
    x,y,u,v=[int(t.get(k)) for k in ('x1','y1','x2','y2')]
    triples.add(frozenset(i for i,(a,b) in P.items() if (a-x)*(v-y)==(b-y)*(u-x)))
t=g.find('{*}circle');x,y,r=[int(t.get(k)) for k in ('cx','cy','r')]
triples.add(frozenset(i for i,(a,b) in P.items() if abs(((x-a)**2+(y-b)**2)**.5-r)<.2))
assert triples=={l for l in lines if l<=H}
print('SVG OK')
