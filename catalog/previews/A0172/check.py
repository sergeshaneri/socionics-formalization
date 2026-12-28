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
import zipfile,csv
folder=root/'agent-researches/vospolnenie_issledovaniy_2026-12-13'
z=zipfile.ZipFile(folder/'arp-orders-calculations.zip')
assert z.testzip() is None
def data(n):return z.read('arp-orders/'+n)
assert data('arp-orders-jung-basis.md')==(folder/'arp-orders-jung-basis.md').read_bytes()
raw=list(csv.reader(data('input_trait_table.csv').decode('utf-8-sig').splitlines()))
assert raw==[row(26)]+list(map(row,range(28,44)))
records=json.loads(data('orders.json'))['results']
out=list(csv.reader(data('orders.csv').decode('utf-8-sig').splitlines()))[1:]
assert len(records)==len(out)==16
for d,c in zip(records,out):
    a=tuple(map(int,d['coordinate_vector_ENTP']))
    assert row(26)[cols.index(tuple(V[a]))+1]==d['trait_column']
    assert d['positive_types']==[t for t,v in zip(T,V[a]) if v]
    assert c==[str(sum(a)),d['dichotomy'],d['coordinate_vector_ENTP'],d['formula_XNOR'],'16']
assert set(tuple(map(int,c[2])) for c in out)==set(B)
