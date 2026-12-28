from pathlib import Path
from zipfile import ZipFile
from collections import Counter, deque
from itertools import combinations, permutations
import csv, json
root=Path(__file__).resolve().parents[3]
z=ZipFile(next((root/'agent-researches').rglob('2026-09-08_model-a_systems_interpretation_computations.zip')))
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
families={tuple(sorted(sum(((c&b).bit_count()%2)<<i for i,c in enumerate((0,)+p)) for b in U)) for p in permutations(range(1,8))}
assert len(families)==30
sizes=[]
for r in J('all_30_affine_structures'):
 c=r['coords'];families.remove(tuple(r['family']))
 A=[];coeff=[]
 for x in T:
  y=[c[P[x][c.index(j)]] for j in U]
  b=y[0];L=[y[j]^b for j in (1,2,4)]
  if y==[b^(L[0] if j&1 else 0)^(L[1] if j&2 else 0)^(L[2] if j&4 else 0) for j in U]:A.append(x)
  coeff.append([b,L[0]^1,L[1]^2,L[2]^4])
 assert A==r['allowed'];sizes.append(len(A))
 if len(A)<16:continue
 V=span(sum(((coeff[x][i]>>j)&1)<<x for x in T) for i in range(4) for j in range(3))
 assert V=={int(a['function_mask']) for a in rows('coefficient_groups') if int(a['structure'])==r['id']}
 B={frozenset(span(v)) for v in combinations([a for a in V if a.bit_count()==8],4) if len(span(v))==16 and all(not w or w.bit_count()==8 for w in span(v))}
 assert B=={frozenset(a['functions']) for a in J('balanced_coefficient_subspaces') if a['structure_id']==r['id']}
 print(r['id'],len(V),len(B),sum(v.bit_count()==8 for v in V))
assert Counter(sizes)=={16:4,8:10,4:8,2:8}
