from pathlib import Path
import ast, csv, json, zipfile
from itertools import combinations, product
from collections import Counter
here = Path(__file__).resolve().parent
fig = json.loads((here/'content.json').read_text('utf8'))['figures']
z = zipfile.ZipFile(here.parents[2]/'agent-researches'/'8T9_orbitals_association_scheme_computations.zip')
assert z.testzip() is None
def text(name):
    return z.read(next(k for k in z.namelist() if k.endswith(name))).decode('utf-8-sig')
def rows(name):
    return list(csv.DictReader(text(name+'.csv').splitlines()))
X = range(8)
def mul(g,h):
    return tuple(g[x] for x in h)
A=[list(csv.reader(text(f'adjacency_R{i}.csv').splitlines())) for i in range(6)]
P=json.loads(text('intersection_numbers.json'))
assert len(P)==36
for k,row in enumerate(rows('orbitals')):
    pairs=set(ast.literal_eval(row['ordered_pairs']))
    assert {(x+1,y+1) for x in X for y in X if A[k][x][y]=='1'}==pairs
for x,y in product(X,repeat=2):
    k,=[i for i in range(6) if A[i][x][y]=='1']
    assert fig[0]['cells'][x][y]==str(k)
    for i,j in product(range(6),repeat=2):
        n=sum(A[i][x][u]==A[j][u][y]=='1' for u in X)
        assert P[f'R{i}*R{j}'].get(f'R{k}',0)==n
        if i==j==1: assert str(n)==fig[1]['cells'][x][y]
