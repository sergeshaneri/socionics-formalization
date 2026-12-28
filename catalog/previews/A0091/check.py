from pathlib import Path
from zipfile import ZipFile
import json,csv,ast,hashlib,itertools
from collections import Counter
here=Path(__file__).resolve().parent
root=here.parents[2]/'agent-researches'
def data(n):return json.loads(z.read(n+'.json'))
def csvrows(n):return [x for x in csv.reader(z.read(n+'.csv').decode('utf-8-sig').splitlines()) if x][1:]
z=ZipFile(root/'socion-braces.zip');assert z.testzip() is None
g=data('group');P=g['positions'];G=g['product'];T=g['types'];X=range(16);F=range(8)
for x,y in itertools.product(X,repeat=2):assert P[G[x][y]]==[P[x][v-1] for v in P[y]]
D=data('marked');B=data('classes');assert len(D)==42 and len(B)==7
assert len(g['aut'])==64
for h,c,i,p in D:
 assert sorted(c)==list(X) and c[0]==0
 orbit={tuple(a[c.index(c[a.index(x)]^c[a.index(y)])] for x in X for y in X) for a in g['aut']}
 assert len(orbit)==sum(k==i for _,_,k,_ in D)
 for x,y in itertools.product(X,repeat=2):
  assert p[G[x][y]]==G[p[x]][p[y]] and p[c.index(c[x]^c[y])]==B[i-1]['plus'][p[x]][p[y]]
  for w in X:assert c[G[x][c.index(c[y]^c[w])]]==c[G[x][y]]^c[G[x][w]]^c[x]
print(Counter(i for _,_,i,_ in D),[len(b['socle']) for b in B])
for name in ['Reinin','TM']:
 c=data(name)['coordinates']['code'];print(name,[j for j,(_,v,_,_) in enumerate(D,1) if all(c.index(c[x]^c[y])==v.index(v[x]^v[y]) for x in X for y in X)])
 print([x for x in X if all(c[G[x][y]]==c[x]^c[y] for y in X)])
for line in z.read('SHA256.txt').decode().splitlines():
 digest,n=line.split(maxsplit=1);assert hashlib.sha256(z.read(n)).hexdigest()==digest
print(len(z.read('SHA256.txt').splitlines()))
assert (root/'socion-braces.md').read_bytes()==z.read('socion-braces.md')
L=z.read('GL.bin');V=z.read('pi.bin');assert len(L)==20160*16 and len(V)==846720*16
assert len({V[i:i+16] for i in range(0,len(V),16)})==846720
for j,(_,c,k,_) in enumerate(D):
 for m in (0,20159):
  i=(20160*j+m)*16;assert V[i:i+16]==bytes(L[m*16+x] for x in c)
