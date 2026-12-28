from pathlib import Path
import json, zipfile, re
from itertools import combinations, product, permutations
here=Path(__file__).resolve().parent
src=here.parents[2]/'agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-11-20_permutation-groups-invariants.md'
fig=json.loads((here/'content.json').read_text('utf8'))['figures']
lines=src.read_text('utf8').splitlines()
X=tuple(range(1,9))
gens=[]
for line in lines:
    if line.startswith('g_') and '&=' in line:
        g=list(X)
        for a,b in re.findall(r'[(]([1-8])\D+([1-8])[)]',line):
            g[int(a)-1],g[int(b)-1]=int(b),int(a)
        gens.append(tuple(g))
assert len(gens)==4
G={X}
while True:
    T=G|{tuple(g[i-1] for i in h) for g in gens for h in G}
    if G==T:break
    G=T
assert len(G)==16
O=[{(g[0],g[j-1]) for g in G} for j in [1,2,3,4,6,8]]
assert list(map(len,O))==[8,8,8,16,16,8] and len(set.union(*O))==64
for row,line in zip(fig[0]['cells'],lines[29:32]):
    assert [int(i) for i in re.findall('[1-8]',line)[1:5]]==[i for i,b in enumerate(row,1) if b=='1']
for a,b in combinations(fig[0]['cells'],2):
    assert all(list(zip(a,b)).count(pair)==2 for pair in product('01',repeat=2))
C={pair:c for c,o in zip('ABCDEF',O) for pair in o}
assert fig[1]['cells']==[[C[i,j] for j in X] for i in X]
for n,total in enumerate([5,24,108,420,1260,2520,2520],2):
    unseen=set(permutations(X,n)); count=0; sig=set()
    while unseen:
        x=unseen.pop(); count+=1
        unseen.difference_update(tuple(g[i-1] for i in x) for g in G)
        sig.add(tuple(C[t] for t in combinations(x,2)))
    assert count==len(sig)==total
