from pathlib import Path
from zipfile import ZipFile
import json,csv,ast,hashlib,itertools
from collections import Counter
here=Path(__file__).resolve().parent
root=here.parents[2]/'agent-researches'
def data(n):return json.loads(z.read(n+'.json'))
def csvrows(n):return [x for x in csv.reader(z.read(n+'.csv').decode('utf-8-sig').splitlines()) if x][1:]
z=ZipFile(root/'socion-affine-checks.zip');assert z.testzip() is None
g=data('group');P=g['positions'];G=g['product'];T=g['types'];X=range(16);F=range(8)
for x,y in itertools.product(X,repeat=2):assert P[G[x][y]]==[P[x][v-1] for v in P[y]]
R=data('Reinin')['coordinates']['code'];M=data('TM')['coordinates']['code']
U=['000','110','001','111','101','011','100','010'];A='ЧИ БЛ ЧС БЭ БС ЧЭ БИ ЧЛ'.split()
def move(c,w):
 u,v,b=map(int,w);return f'{u^(c&1)}{v^((c>>1)&1)}{b^(c>>3)^((c>>2)&v)}'
rows=csvrows('models');assert len(rows)==128
for t,a,w,i,o,r,m in rows:
 x=T.index(t);j=A.index(a);assert w==U[j]==m==move(M[x],o) and int(i)==P[x][j] and U[int(i)-1]==o==r==move(R[x],w)
assert P[12]==[1,4,3,2,5,8,7,6] and P[4]==[8,5,6,7,4,1,2,3]
for x,y in itertools.product(X,repeat=2):
 assert R[G[x][y]]==R[x]^R[y]^((R[x]<<1)&(R[y]<<2)&8)
 assert M[G[x][y]]==M[x]^M[y]^((M[y]<<1)&(M[x]<<2)&8)
L=csvrows('laws');assert len(L)==len(data('marked'))==42
for (num,k,name,a,b,aspects,functions),(_,c,i,_) in zip(L,data('marked')):
 assert k=='B'+str(i)
 def test(h):return all(h[c.index(c[x]^c[y])]==h[x]^h[y]^h[0] for x in X for y in X)
 f={A[j] for j in F if test([int(U[p[j]-1],2) for p in P])};r={str(j+1) for j in F if test([int(U[p.index(j+1)],2) for p in P])}
 assert (len(f),len(r),f,r)==(int(a),int(b),set(aspects.split()),set(functions.split()))
print([(x[0],x[2],x[5],x[6]) for x in L if x[3:5]!=['0','0']])
