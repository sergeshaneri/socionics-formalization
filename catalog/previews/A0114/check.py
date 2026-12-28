from pathlib import Path
import csv, json, zipfile, itertools
here = Path(__file__).resolve().parent
root = here.parents[2]
fig = json.loads((here/'content.json').read_text(encoding='utf8'))['figures']
registry = json.loads((root/'catalog/registry.json').read_text(encoding='utf8'))['artifacts']
def path(i):
    return root / next(r for r in registry if r['id']==f'A0{i}')['source_files'][0]['path']
def archive(i):
    z = zipfile.ZipFile(path(i))
    assert z.testzip() is None
    return z
def table(z, name):
    return list(csv.reader(z.read(name).decode('utf-8-sig').splitlines()))
z=archive(114)
assert z.read(path(113).name)==path(113).read_bytes()
t=table(z,'types_by_temperament.csv')[1:]
a=table(z,'intertype_table_temperament_order.csv')
assert a[0][1:]==[x[1] for x in t]==[x[0] for x in a[1:]]
classes={r:r1+r2 for r1,r2,rs in table(z,'temperament_quotient_blocks.csv')[1:] for r in rs.split('; ')}
codes=[int(''.join(x[2:6]),2) for x in t]
assert len(set(codes))==16
def mul(x,y):return x^y^(6 if (x&1 and ((y>>1)^(y>>2))&1) else 0)
def tau(x):return str(x>>3)+str(x&1)
for u,x in enumerate(codes):
    for v,y in enumerate(codes):
        assert tau(mul(x,y))==tau(x^y)==classes[a[u+1][v+1]]
for u,v in itertools.product(range(0,16,4),repeat=2):
    block=[row[v+1:v+5] for row in a[u+1:u+5]]
    assert all(len(set(r))==4 for r in block+list(zip(*block)))
key={'А':'Активация','К':'Квазитождество','+':'Заказ: +Ben','−':'Заказ: Ben+'}
for i,row in enumerate(fig[0]['cells']):
    assert [key[x] for x in row]==a[i+1][9:13]
    k=row.index('+')
    assert fig[1]['mapping'][i]==k and a[k+9][i+1]==key['−']
