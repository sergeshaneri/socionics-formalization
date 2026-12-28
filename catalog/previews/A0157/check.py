from pathlib import Path
import json, zipfile, re
from itertools import combinations, product, permutations
here=Path(__file__).resolve().parent
src=here.parents[2]/'agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-12-04_permutation-groups-invariants.md'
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
P=[[set(map(int,re.findall('[1-8]',b))) for b in line.split('|')[2].split('∣')] for line in lines[51:57]]
def code(pair,t):return [str(int(any(set(pair)<=b for b in P[i]))) for i in t]
for o,row in zip(O,fig[0]['cells']):assert all(code(x,(0,1,3))==row for x in o)
N={t:len({tuple(code(x,t)) for x in product(X,repeat=2)}) for t in combinations(range(6),3)}
assert sum(v==6 for v in N.values())==6
assert fig[1]['cells']==[[str(N[a,b,c]) for c in range(3,6)] for a,b in combinations(range(3),2)]
