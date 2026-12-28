"""Python 3, stdlib. Run anywhere inside a checkout; no archived code imported."""
from pathlib import Path
from itertools import product
from collections import Counter
import json

if not __debug__:
    raise RuntimeError('Run without -O')
folder = Path(__file__).resolve().parent
root = folder.parents[2]
f, h = json.loads((folder/'content.json').read_text('utf-8-sig'))['figures']
source = root/'formalization/equivariant-8T9/project_sources/09-markdown-1-.md'
lines = source.read_text('utf-8-sig').replace('\\','').replace('*','').splitlines()


def row(n):
    return [s.strip() for s in lines[n-1].strip().strip('|').split('|')]


def table(start, end):
    return {k:v for k,*v in map(row, range(start,end+1)) if k}


models = table(6,24)
traits = table(28,43)
T = list(models)
P = range(8)  # zero based, ordinary function order
assert len(T)==16 and set(T)==set(traits)
assert all(len(m)==len(set(m))==8 for m in models.values())
g = {x:tuple(models[x].index(a) for a in models['ИЛЭ']) for x in T}
name = {p:x for x,p in g.items()}
assert len(name)==16
inputs = [int(s[0])-1 for s in row(72)[1:]]
rel = {k:tuple(int(v[inputs.index(i)])-1 for i in P) for k,v in table(74,89).items()}
assert len(rel)==16 and set(rel.values())==set(name)
assert [name[p] for p in rel.values()]==T


def mul(x,y):  # y first
    return name[tuple(g[x][i] for i in g[y])]


def inv(x):
    return name[tuple(g[x].index(i) for i in P)]


def bits(x,*cols):
    return tuple(1-int(traits[x][j]) for j in cols)


def text(seq):
    return ''.join(map(str,seq))


pairs = list(product(T, repeat=2))
unit = 'ИЛЭ'
S = 'СЭЭ'
R,Q = 'ИЭЭ','ЛИЭ'
assert name[rel['Родственные']]==R and name[rel['Квазитождество']]==Q
assert mul(R,Q)==name[rel['Передача Заказа']]=='ЛСЭ'
assert mul(Q,R)==name[rel['Прием Заказа']]=='ЭИЭ'
assert name[rel['Суперэго']]==S
assert inv('ЛСИ')=='ЭИИ'
order = {x:1 if x==unit else 2 if mul(x,x)==unit else 4 for x in T}
assert Counter(order.values())=={1:1,2:11,4:4}
for x,y in pairs:
    e,u,d,m,r = bits(x,1,2,4,8,14)
    assert r==u^d^m
    assert mul(x,x)==(S if d*r else unit)
    a,b,c,l,s = bits(y,1,2,4,8,14)
    assert bits(mul(x,y),1,2,4,8)==(e^a,u^b^(d*s),d^c,m^l^(d*s))
    assert mul(mul(x,y),inv(mul(y,x)))==(S if (d*s)^(c*r) else unit)

from zipfile import ZipFile
from hashlib import sha256
import csv
prefix = 'research_8t9_2026-09-29/'
with ZipFile(root/'agent-researches/2026-09-29_8T9-chetnost-funkciy-i-most-E16.zip') as z:
    assert z.testzip() is None
    manifest = json.loads(z.read(prefix+'manifest.json'))['files']
    for n,v in manifest.items():
        data = z.read(prefix+n)
        assert v==dict(bytes=len(data),sha256=sha256(data).hexdigest())
    assert z.read(prefix+'source/markdown_tables.md')==source.read_bytes()
    saved = json.loads(z.read(prefix+'results/results.json'))
    csv_rows = list(csv.DictReader(z.read(prefix+'results/traits.csv').decode().splitlines()))
code = {x:bits(x,1,14,12,4) for x in T}
assert len(set(code.values()))==16
for k,p in rel.items():
    assert tuple(saved['relation_to_coordinate'][k])==code[name[p]]
for x,y in pairs:
    E,I,J,D = code[x]
    a,b,c,d = code[y]
    assert code[mul(x,y)]==(E^a,I^b,J^c^(D*b),D^d)
assert len(csv_rows)==15
masks, counts, labels = [], [], []
blocks = set()
for j,v in enumerate(csv_rows,1):
    mask = v['mask_EIJD']
    assert v['trait']==row(26)[j+1]
    col = {x:bits(x,j)[0] for x in T}
    for x in T:
        assert col[x]==sum(int(i)*a for i,a in zip(mask,code[x]))%2
    for x,y in pairs:
        assert col[mul(x,y)]^col[x]^col[y]==int(mask[2])*code[x][3]*code[y][1]
    char = all(col[mul(x,y)]==col[x]^col[y] for x,y in pairs)
    desc = char and all(g[x][0]!=g[y][0] or col[x]==col[y] for x,y in pairs)
    assert str(char)==v['group_character'] and str(desc)==v['descends_to_8_functions']
    if char:
        K = [x for x in T if not col[x]]
        count = sum(order[x]==4 for x in K)
        assert count==int(v['kernel_order4_elements'])
        counts.append(count)
        masks.append(list(mask))
        labels.append(v['trait'])
        if desc:
            blocks.add(text(sorted({g[x][0]+1 for x in K})))
assert blocks=={'1368','1357','1234'} and len(masks)==7
assert f['cells']==masks and h['values']==counts and h['labels']==labels
assert f['rows']==['⊕'.join(a for a,b in zip('EIJD',m) if b=='1') for m in masks]
print(counts, sorted(blocks))
