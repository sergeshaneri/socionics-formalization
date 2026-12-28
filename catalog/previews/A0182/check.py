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
z=archive(182)
ops=json.loads(z.read('imprimitivity-03/operators.json'))
rows=json.loads(z.read('imprimitivity-03/correspondence.json'))['rows']
assert len(rows)==len(ops)==16
for r in rows:
    p=ops[r['relation']]
    assert [p[i-1] for i in (1,5,6,2,8,4,3,7)]==r['images_in_source_order']
    assert [r['aspects_1_to_8'].index(a)+1 for a in rows[0]['aspects_1_to_8']]==p
def action(p,B):
    return [''.join(sorted(str(p[int(x)-1]) for x in b)) for b in B]
parts=['1368 2457','1357 2468','1234 5678','13 24 57 68','15 26 37 48','17 28 35 46']
for part,cols,k in zip(parts,[(2,),(15,),(16,),(2,15),(3,5,9),(4,5,10)],(2,2,2,4,8,8)):
    B=part.split();images=[action(ops[r['relation']],B) for r in rows]
    assert all(sorted(v)==B for v in images) and len(set(map(tuple,images)))==k
    keys=[tuple(r['signs'][i-1] for i in cols) for r in rows]
    for i,j in itertools.product(range(16),repeat=2):
        assert (images[i]==images[j])==(keys[i]==keys[j])
for f in fig:
    assert f['cells']==[action(ops[t],f['cols']) for t in ('Приём заказа','Приём контроля','Передача контроля')]
assert z.read('imprimitivity-03/article.pdf')!=path(181).read_bytes()
