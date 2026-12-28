from pathlib import Path
from zipfile import ZipFile
from collections import Counter, deque
from itertools import combinations, permutations
import csv, json
root=Path(__file__).resolve().parents[3]
z=ZipFile(next((root/'agent-researches').rglob('2026-09-08_trait-systems_computations.zip')))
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
S=list(rows('selectors'));counts=[]
for a in J('systems_summary'):
 k=sum(1<<i for i,m in enumerate(['ed','eq','dq','edq']) if m in a['h'].split('+'))
 H=lambda v:h(k,v)
 V=[]
 for row in S:
  if int(row['system'])!=a['id']:continue
  v=u(int(row['relation_x']))
  w=mask(lambda x:((x&1)&(v>>1))^H(u(x))^H(v)^H(u(x)^v))
  assert w.bit_count()==int(row['weight_on_16_types'])
  V.append(w)
 assert len(V)==16 and len(set(V)-{0})==a['selector_count']
 counts.append(a['selector_count'])
 if a['id'] in (1,3):print(a['id'],[V[x].bit_count() for x in (0,1,2,3,8,9,10,11)])
assert Counter(counts)=={1:2,3:4,7:10}
