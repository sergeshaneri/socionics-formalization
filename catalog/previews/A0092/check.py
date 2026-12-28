from pathlib import Path
from zipfile import ZipFile
import json,csv,ast,hashlib,itertools
from collections import Counter
here=Path(__file__).resolve().parent
root=here.parents[2]/'agent-researches'
def data(n):return json.loads(z.read(n+'.json'))
def csvrows(n):return [x for x in csv.reader(z.read(n+'.csv').decode('utf-8-sig').splitlines()) if x][1:]
z=ZipFile(root/'socion-research.zip');assert z.testzip() is None
for line in z.read('MANIFEST.sha256').decode().splitlines():
 digest,n=line.split(maxsplit=1);assert hashlib.sha256(z.read(n)).hexdigest()==digest
print(len(z.read('MANIFEST.sha256').splitlines()))
for d in ['socion-affine-checks','socion-braces','translations']:
 with ZipFile(root/(d+'.zip')) as other:
  assert all(other.read(n)==z.read(d+'/'+n) for n in other.namelist())
 name=d.removesuffix('-checks')+'.md';assert z.read(d+'/'+name)==(root/name).read_bytes()
 assert z.read(d+'/group.json')==z.read('translations/group.json')
