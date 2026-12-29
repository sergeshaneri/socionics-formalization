"""Python 3.9+. All dot products and tests are exact."""
import json, csv, sys
from pathlib import Path
from fractions import Fraction
from itertools import product
if not __debug__:
    raise RuntimeError("Run without -O")
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]) if len(sys.argv)>1 else root/'results'
out.mkdir(exist_ok=True)
def write(name,header,rows):
    with (out/(name+'.csv')).open('w',encoding='utf8',newline='') as f:
        csv.writer(f,lineterminator='\n').writerows([header,*rows])
A,B,H=json.loads((root/'input/tables.json').read_text(encoding='utf8'))
X=range(16)
odd=X[1::2]
def sign(i): return (-1)**(i%2)
def wal(i,x): return sign(bin(i&x).count('1'))
def dot(f,g): return Fraction(sum(a*b for a,b in zip(f,g)),16)
def gram(F,G): return [[dot(f,g) for g in G] for f in F]
I=[[int(i==j) for j in X] for i in X]
models={t:m for t,*m in A[1:] if t}
types={sum((1-int(row[j]))*w for j,w in zip([2,5,15,3],[8,4,2,1])):row[0] for row in B[1:]}
assert len(types)==len(models)==16 and types[0]=='ИЛЭ'
m=[models[types[i]] for i in X]
p=[tuple(row.index(a)+1 for a in m[0]) for row in m]
args=[int(x.split()[0]) for x in H[0][1:]]
rel={tuple(int(row[args.index(i)+1]) for i in range(1,9)):row[0] for row in H[1:]}
assert set(rel)==set(p) and len(rel)==16
def mul(x,y): return p.index(tuple(p[x][j-1] for j in p[y]))
for x,y in product(X,repeat=2):
    assert mul(x,y)==(x^y^((x>>2&1)*(y>>1&1)))
inv=[mul(mul(x,x),x) for x in X]
assert all(mul(x,inv[x])==0 for x in X)
write('group',['x',*X],([x,*[mul(x,y) for y in X]] for x in X))
R=[[wal(i,x) for x in X] for i in X]
names={}
for j,name in enumerate(B[0][1:],1):
    values={row[0]:2*int(row[j])-1 for row in B[1:]}
    names[R.index([values[types[x]] for x in X])]=name
assert len(names)==16
M=R.copy()
tm=names.copy()
audit=[]
for line in (root/'input/tm.txt').read_text(encoding='utf8').splitlines():
    k,name,raw,fix,*tet=line.split()
    i=int(k)
    tm[i]=name
    def col(pair):
        return [1 if all(row[int(j)-1] in tet for j in pair) else -1 for row in m]
    M[i]=col(fix)
    audit.append([i,name,raw,col(raw).count(1),fix,M[i].count(1)])
    assert audit[-1][3]==(0 if i in (13,15) else 8)
write('audit','i name raw count corrected count_fixed'.split(),audit)
assert M==[[f[inv[x]] for x in X] for f in R]
assert gram(R,R)==gram(M,M)==I
for F in (R,M):
    for i,j in product(X,repeat=2):
        assert [a*b for a,b in zip(F[i],F[j])]==F[i^j]
    assert [i for i,f in enumerate(F) if all(f[mul(x,y)]==f[x]*f[y] for x,y in product(X,repeat=2))]==list(X[::2])
write('indices',['i','type','relation','R','M','A0048','inverse',*range(1,9)],([i,types[i],rel[p[i]],names[i],tm[i],tm[i^4] if i%2 else tm[i],inv[i],*p[i]] for i in X))
def matrix(name,F):
    write(name,['i',*X],([i,*row] for i,row in enumerate(F)))
matrix('R',R)
matrix('M',M)
C=gram(R,M)
matrix('C',C)
assert gram(C,C)==[[Fraction(a,16) for a in row] for row in I]
for i,j in product(X,repeat=2):
    k=i^j
    assert C[i][j]==(I[i][j] if i%2==0 else Fraction(sign(k==6),2) if k in (0,2,4,6) else 0)
    assert sum(C[l][j]*R[l][i] for l in X)==M[j][i]
def translate(f,g,left):
    return [f[mul(inv[g],x) if left else mul(x,g)] for x in X]
moves=[]
for i,g,left in product(X,X,[True,False]):
    for label,F in [('R',R),('M',M)]:
        v=translate(F[i],g,left)
        j=i^((2*(g>>2&1) if left==(label=='R') else 4*(g>>1&1))*(i&1))
        assert v==[v[0]*a for a in F[j]]
        moves.append([label,'L' if left else 'R',g,i,j,v[0]])
write('moves','basis side g i j sign'.split(),moves)
shifts=[]
for h in X[::2]:
    J=[inv[x]^(wal(h,x)<0) for x in X]
    assert all(J[mul(x,y)]==mul(J[y],J[x]) for x,y in product(X,repeat=2))
    origins=[t for t in X if J==[mul(mul(t,inv[x]),t)^mul(t,t) for x in X]]
    assert len(origins)==(4 if h<8 else 0)
    D=gram(R,[M[i^h] if i%2 else M[i] for i in X])
    assert D==list(map(list,zip(*D)))
    assert sum(D[i][i] for i in X)==sum(x==J[x] for x in X)
    shifts.append([h,' '.join(map(str,origins)),sum(D[i][i] for i in X),*[sum(D[i][i] for i in odd if i>>3==a) for a in (0,1)]])
    matrix('C_shift'+str(h),D)
write('shifts','h origins trace trace0 trace1'.split(),shifts)
angles=[]
for a,u,v in product(range(2),(2,4,6),(2,4,6)):
    def pairs(step):
        return [(i,i^step) for i in odd if i>>3==a and i<(i^step)]
    for P,Q in product(pairs(u),pairs(v)):
        x,y,z,w=[C[i][j] for i,j in product(P,Q)]
        assert x*x+y*y+z*z+w*w==1
        det=abs(x*w-y*z)
        assert det==(0 if u==v else Fraction(1,2))
        angles.append([a,u,v,*P,*Q,det,'0 90' if not det else '45 45'])
write('angles','a u v i j k l absdet degrees'.split(),angles)
for t in X:
    h=(t&2)*2+(t&4)//2
    for i,x in product(X,repeat=2):
        j=i^h if i%2 else i
        assert R[i][mul(mul(t,inv[x]),t)]==R[i][mul(t,t)]*M[j][x]
        assert M[i][mul(t,x)]*M[i][t]==M[i^((t&2)*2*(i%2))][x]
        assert R[i][mul(t,x)]*R[i][t]==R[i^((t&4)//2*(i%2))][x]
print('OK: 16 types, 256 products, 1024 translations, 8 alignments, 72 plane pairs, 16 origins')
