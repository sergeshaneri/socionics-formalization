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
z=archive(183)
prefix='imprimitivity-diagram-sources/'
raw=z.read(prefix+'data/relations.md').decode('utf-8-sig')
a={}
for l in raw.splitlines():
    if '**' not in l:continue
    name,*v=[s.strip(' *') for s in l.split('|')[1:-1]]
    d=dict(zip([1,5,6,2,8,4,3,7],map(int,v)))
    a[name]=[d[i] for i in range(1,9)]
    assert sorted(a[name])==list(range(1,9))
assert len(a)==16
script=z.read(prefix+'render.py').decode('utf8')
b=json.loads(archive(182).read('imprimitivity-03/operators.json'))
for t in ('Заказа','Контроля'):
    x='Прием '+t;y='Передача '+t
    assert f'"{y}": "{x}"' in script
    assert [a[x][i-1] for i in a[y]]==list(range(1,9))
    assert a[y]==b['Передача '+t.lower()]
for f,key,intersection in zip(fig,['Прием Заказа','Передача Заказа'],[{2,8},{1,7}]):
    assert f['mapping']==[x-1 for x in a[key]]
    B={1,2,7,8};assert B&{a[key][i-1] for i in B}==intersection
