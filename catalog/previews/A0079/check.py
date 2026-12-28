from pathlib import Path
import json, re
root=Path(__file__).resolve().parents[3]
lines=(root/'sources/primary/markdown таблицы.md').read_text(encoding='utf8').splitlines()
def row(n):
    return [s.strip() for s in lines[n-1].replace(chr(92),'').replace('*','').split('|')[1:-1]]
M={t:m for t,*m in map(row,range(6,25)) if t}
T={t:[None,*map(int,v)] for t,*v in map(row,range(28,44))}
assert len(M)==16 and M.keys()==T.keys()
def carrier(start):
    return {k if start==49 else int(re.search('[0-9]',k)[0]):[None,*[int(x=='+') for x in v]] for k,*v in map(row,range(start,start+8))}
I,F=carrier(49),carrier(62)
def bits(v,*cols):return [v[i] for i in cols]
from itertools import product
from collections import Counter
B=list(product((0,1),repeat=4))
X=[bits(v,2,4,8,15) for v in T.values()]
assert set(map(tuple,X))==set(B)
V={a:[int(sum(i*(1-j) for i,j in zip(a,x))%2==0) for x in X] for a in B}
cols=list(zip(*(v[1:] for v in T.values())))
assert len(set(cols))==16 and set(cols)==set(map(tuple,V.values()))
for a,b in product(B,repeat=2):
    q=tuple(i^j for i,j in zip(a,b))
    assert V[q]==[int(i==j) for i,j in zip(V[a],V[b])]
    assert sum(2*i-1 for i in V[q])==16*(a==b)
assert Counter(map(sum,B))==dict(enumerate([1,4,6,4,1]))
assert {tuple(sorted((a,a^7))) for a in range(16)}=={(0,7),(8,15),(3,4),(2,5),(1,6),(11,12),(10,13),(9,14)}
for t,m in M.items():
    s=''.join(x[1] for x in m[:4]); assert all(m[i][1]==m[k][1] for i,k in enumerate([6,7,4,5]))
    assert len(set(s))==4
    direct=s in 'ИЛСЭИЛСЭ'; reverse=s in 'ИЭСЛИЭСЛ'
    d=set(s[:2]) in [{'И','Л'},{'С','Э'}]; n=s[0] in 'ИС'
    assert direct!=reverse and [d,n,direct]==bits(T[t],5,15,11) and direct==(d==n)
assert sum(v[11] for v in T.values())==8
