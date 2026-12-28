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
import hashlib
z=archive(115)
for name,size,digest in table(z,'SHA256SUMS.csv')[1:]:
    data=z.read(name)
    assert len(data)==int(size) and hashlib.sha256(data).hexdigest()==digest
assert z.read(path(116).name)==path(116).read_bytes()
G=range(16)
def mul(x,y):return x^y^(3 if (x&3) in (1,2) and y&4 else 0)
def h(a,x):return (a&x).bit_count()%2
names={r[6]:int(r[0],2) for r in table(z,'elements.csv')[1:]}
masks={}
for mask,name,k,ok,*_ in table(z,'traits_character_test.csv')[1:]:
    a=int(mask,2);masks[name]=a
    assert h(a,3)==int(k)
    assert (ok=='True')==(k=='0')==all(h(a,mul(x,y))==h(a,x)^h(a,y) for x in G for y in G)
lines=[];groups=[]
for idx,ts,kind,rs,temp in table(z,'fano_plane_lines_and_intersections.csv')[1:]:
    line={masks[t] for t in ts.split('; ')};lines.append(line)
    a,b,c=line;assert a^b==c
    group={x for x in G if not any(h(t,x) for t in line)};groups.append(group)
    assert group=={names[r] for r in rs.split('; ')} and len(group)==4 and 3 in group
    assert (kind=='C4')==any(mul(x,x)==3 for x in group)
assert len(set(map(frozenset,lines)))==7
assert fig[0]['cells']==[list(f'{x:04b}'+str(h(3,x))) for x in (2,4,2^4,mul(2,4))]
assert all(s in lines for s in [{3,11,8},{3,7,4},{8,12,4},{3,15,12},{8,15,7},{4,15,11},{11,7,12}])
