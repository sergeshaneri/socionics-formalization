from pathlib import Path
from zipfile import ZipFile
from collections import Counter, deque
from itertools import combinations, permutations
import csv, json
root=Path(__file__).resolve().parents[3]
z=ZipFile(next((root/'agent-researches').rglob('2026-09-09_joint-invariants_minimal-formulas_computations.zip')))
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
def obs(m,i):return sum((m>>P[x][i-1]&1)<<x for x in T)
a=obs(30,1)^obs(30,4)
b=obs(90,1)^(obs(60,1)&obs(60,2))^(obs(150,1)&obs(150,2))
assert a^65535==b==4080
assert obs(60,1)^obs(60,2)==15420
assert b not in span([65535]+[obs(m,i+1) for m in (60,90,150) for i in U])
for s,d in J('best_formulas').items():
 assert len(d)==602
 for n in (8,4,2):
  assert Counter(str(v['polynomial_cost'][0]) for k,v in d.items() if int(k).bit_count()==n)==J('summary')[s][str(n)]['polynomial_degrees']
print([format(w,'016b')[::-1] for w in [obs(30,1),obs(30,4),b]])
G=J('xor_graphs');assert len(G)==290
for g in G:
 dist={0:0};q=deque([0])
 while q:
  x=q.popleft()
  for v in g['generators']:
   if x^v not in dist:dist[x^v]=dist[x]+1;q.append(x^v)
 assert len(dist)==g['reachable'] and max(dist.values())==g['diameter']
 raw=data('xor_distances_%03d.bin'%g['id'])
 assert all(raw[x>>1]==d for x,d in dist.items())
 if not g['id']:print(dist)
print(Counter(g['diameter'] for g in G))
