from pathlib import Path
from zipfile import ZipFile
from collections import Counter, deque
from itertools import combinations, permutations
import csv, json
root=Path(__file__).resolve().parents[3]
z=ZipFile(next((root/'agent-researches').rglob('2026-09-08_waffle-systems_computations.zip')))
def data(file):return z.read(next(n for n in z.namelist() if n.endswith('/'+file)))
def J(file):return json.loads(data(file+'.json'))
def rows(file):return csv.DictReader(data(file+'.csv').decode().splitlines())
M={15-int(c,2):a for name,c,*a in map(str.split,data('models.txt').decode().splitlines()) if a}
T=range(16); U=range(8)
P=[tuple(M[0].index(a) for a in M[x]) for x in T]
def span(xs):
 s={0}
 for a in xs:s|={x^a for x in s}
 return s
def u(x):return (x>>1&4)|((x^(x>>1))&2)|(x&1)
def h(k,v):return sum(1 for i,m in enumerate([6,5,3,7]) if k>>i&1 and v&m==m)%2
def mask(f):return sum(f(x)<<x for x in T)
O=span(mask(lambda x:(u(x)&b)>0) for b in (1,2,4))
for x in T:
 for y in T:
  r=P.index(tuple(P[x][j] for j in P[y]))
  assert r==x^y^(6 if x&1 and u(y)&2 else 0)
K=[a['k'] for a in J('system_index')]
W={k:{v^mask(lambda x:h(k,u(x))) for v in O} for k in T}
D=[O|{w^mask(lambda x:x>>2&1) for w in W[k]} for k in K]
for i,j in combinations(T,2):
 k=K[i]^K[j]
 s={x^y for x in D[i] for y in D[j]}
 assert len(s)==32 and s-D[i]-D[j]==W[k]
 assert [i+1,j+1] in J('waffle_summary')[k-1]['pairs']
for k in range(1,16):
 assert W[k]=={r['mask'] for r in J('all_120_waffle_traits') if r['waffle_id']==k}
 assert Counter(min(w.bit_count(),16-w.bit_count()) for w in W[k])==({4:4,8:4} if k<8 else {2:1,6:7})
print(K,[K.index(k^4)+1 for k in K])
