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
# Образы по образующим на с. 7
D,Z,R,S,B=[tuple(map(int,t)) for t in ('56781234','21436587','14325876','34127856','32147658')]
def closure(*gens):
    g={tuple(range(1,9))}
    while True:
        h=g|{tuple(a[i-1] for i in b) for a in gens for b in g}
        if h==g:return g
        g=h
G=closure(D,Z,R);A=closure(D,Z,S);H=closure(D,R,B)
assert [len(x) for x in (G,A,H)]==[16,8,8] and A|H<=G
for group in (A,H):
    assert all([a[x-1] for x in a]==list(range(1,9)) for a in group)
assert fig[0]['cells']==[['1' if y in {p[x] for p in group} else '0' for y in range(1,9)] for group in (A,H) for x in (0,1)]
assert all(len({p[i::2] for p in H})==4 for i in (0,1))
assert fig[1]['mapping']==[x-1 for x in Z]
