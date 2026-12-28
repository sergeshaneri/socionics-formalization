from pathlib import Path
from itertools import combinations, permutations, product
from collections import Counter
import json, zipfile
root=Path(__file__).resolve().parents[3]
def j(name='verification-results.json'):
    with zipfile.ZipFile(root / ARCHIVE) as f:
        return json.loads(f.read(name))
ARCHIVE='agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-10-30_mathematical-socionics-verification.zip'
G=range(16)
def m(x,y):return x^y^((x&2)*(y&1)*4)
inv=[next(y for y in G if not m(x,y)) for x in G]
T=j('tetrachotomies_217.json')
assert len({tuple(sorted(r['block_masks'])) for r in T})==len(T)==217
for r in T:
 assert sorted(sum(r['blocks'],[]))==list(G)
 for b,h,mask in zip(r['blocks'],r['formula_masks'],r['block_masks']):
  assert sum(1<<x for x in b)==mask and sum(1<<x for x in {m(x,inv[y]) for x in b for y in b})==h and h.bit_count()==4
for name,rows in j('matrix_bases_96.json').items():
 F={v:tuple((v&(x^(8 if name!='Reinin' and x&3==3 else 0))).bit_count()%2 for x in G) for v in range(1,16)}
 bases=[b for b in combinations(F,4) if len(set(zip(*(F[i] for i in b))))==16]
 good=[list(b) for b in bases if all(tuple(F[i][m(g,x)]^F[i][g] for x in G) in [F[t] for t in b] for i in b for g in G)]
 assert len(bases)==840 and sorted(good)==sorted(rows) and len(rows)==48
 print(name,len(bases),len(good),good[0])
