import csv,json,sys
from itertools import combinations
from pathlib import Path
if not __debug__: raise RuntimeError("Do not use -O")
out=Path(sys.argv[1] if len(sys.argv)>1 else 'results')
out.mkdir(exist_ok=True)
def save(name,header,rows):
    with (out/(name+'.csv')).open('w',newline='',encoding='utf8') as f:
        csv.writer(f,lineterminator='\n').writerows([header.split(),*rows])
A,B,_=json.loads(Path('input/tables.json').read_text())
models={t:m for t,*m in A[1:] if t}
bits={row[0]:row[1:] for row in B[1:]}
lines=Path('input/models.md').read_text().replace(chr(92),'').replace('*','').splitlines()
def table(lines):
    return {a:b for s in lines if s.startswith('|') for a,*b in [[x.strip() for x in s.split('|')[1:-1]]] if a}
assert table(lines[5:24])==models and table(lines[27:43])==bits
names=list(table(lines[5:24]))
X=range(16)
code=[sum((1-int(bits[t][j]))*w for j,w in zip([1,4,14,2],[8,4,2,1])) for t in names]
assert sorted(code)==list(X)
save('bridge','A0264 label A0265',zip(X,names,code))
pairs=list(combinations(X,2))
def part(v):
    return sum(1<<k for k,(i,j) in enumerate(pairs) if v[i]==v[j])
def closure(S):
    top=(1<<120)-1
    C={top}
    for p in sorted(S): C|={p&q for q in C}
    return C-{0,top}
def dot(i,x): return (i&x).bit_count()%2
def inv(x): return x^int(x&6==6)
R0=[part([dot(i,x) for x in code]) for i in X]
T0=[part([dot(i,inv(x)) for x in code]) for i in X]
assert set(R0)=={part([bits[t][i] for t in names]) for i in X}
for line in Path('input/tm.txt').read_text().splitlines():
    i,name,raw,pos,*group=line.split()
    assert T0[int(i)]==part([all(models[t][int(k)-1] in group for k in pos) for t in names])
alpha=[int(all(models[t][k] in ("ЧИ","БС","ЧЭ","БЛ") for k in (0,4))) for t in names]
assert set(T0)=={part([dot(i&14,x)^((i&1)*v) for x,v in zip(code,alpha)]) for i in X}
R,T=closure(R0),closure(T0)
S=R|T
C=closure(S)
def mul(x,y): return x^y^((x>>2&1)*(y>>1&1))
G=set()
for k in (2,4,8):
    for sub in combinations(X[1:],k-1):
        H=(0,)+sub
        if all(mul(x,y) in H for x in H for y in H):
            G.add(part([min(mul(x,y) for y in H) for x in code]))
assert len(G)==33 and G<=S
def chains(V):
    up={x:sorted(y for y in V if x!=y and x&y==x) for x in V}
    L=[[(x,) for x in sorted(V)]]
    while L[-1]: L.append([a+(y,) for a in L[-1] for y in up[a[-1]]])
    return L[:-1]
D=chains(S)
E=chains(C)
Q=[sorted(set(v)-set(w)) for v,w in zip(E,D+[[]])]
def ones(x):
    while x:
        b=x&-x
        yield b.bit_length()-1
        x-=b
def apply(cols,v):
    y=0
    for i in ones(v): y^=cols[i]
    return y
def reduce2(cols,kernel=False):
    base={}
    ker=[]
    for i,v in enumerate(cols):
        w=1<<i if kernel else 0
        while v:
            k=v.bit_length()
            if k not in base:
                base[k]=(v,w)
                break
            a,b=base[k]
            v^=a
            w^=b
        else:
            if kernel: ker.append(w)
    return len(base),ker
def rank(cols):
    # Independent row reduction on the transpose using sets and least pivots
    rows={}
    for j,c in enumerate(cols):
        for i in ones(c): rows.setdefault(i,set()).add(j)
    piv={}
    for v in rows.values():
        while v:
            k=min(v)
            if k not in piv:
                piv[k]=v
                break
            v.symmetric_difference_update(piv[k])
    n=reduce2(cols)[0]
    assert n==len(piv)
    return n
def boundaries(L,label):
    ds=[[0]*len(L[0])]
    for k in range(1,len(L)):
        ix={a:i for i,a in enumerate(L[k-1])}
        ds.append([sum(1<<ix[b] for i in range(k+1) if (b:=a[:i]+a[i+1:]) in ix) for a in L[k]])
        assert all(apply(ds[k-1],v)==0 for v in ds[k])
    r=[rank(d) for d in ds]+[0]
    for k,a in enumerate(L): summary.append([label,k,len(a),r[k],len(a)-r[k]-r[k+1]])
    return ds
summary=[]
d=boundaries(D,'D')
e=boundaries(E,'E')
boundaries(Q,'relative')
save('homology','complex degree f rank betti',summary)
idx=[{a:i for i,a in enumerate(v)} for v in E]
Z=[apply([1<<idx[2][a] for a in D[2]],z) for z in reduce2(d[2],True)[1]]
B3=e[3]
r=rank(B3)
U=[v>>len(B3) for v in reduce2(B3+Z,True)[1] if v>>len(B3)]
K=[apply(Z,u) for u in U]
W=reduce2(B3,True)[1]
assert rank(W)==330 and rank(Z)==128 and all(apply(e[2],v)==0 for v in Z)
assert (len(Z),len(K),len(W),rank(B3+Z)-r)==(128,118,330,10)
assert rank(K)==118 and rank(B3+K)==r
rows=[]
maps=[]
for h in X[::2]:
    p=[code.index(inv(x)^dot(h,x)) for x in code]
    assert all(p[p[i]]==i for i in X)
    maps.append([h,*p])
    perm=[1<<pairs.index(tuple(sorted((p[i],p[j])))) for i,j in pairs]
    F={a:apply(perm,a) for a in C}
    assert set(F.values())==C and {F[a] for a in R}==T and {F[a] for a in T}==R
    assert all(apply(perm,R0[i])==T0[i^(h if i%2 else 0)] for i in X)
    J=[[idx[k][tuple(F[x] for x in a)] for a in L] for k,L in enumerate(E)]
    assert all(j[j[i]]==i for j in J for i in range(len(j)))
    def delta(k,V):
        return [v^sum(1<<J[k][i] for i in ones(v)) for v in V]
    nz=delta(2,Z)
    nk=delta(2,K)
    nw=delta(3,W)
    assert rank(K+nk)==118 and all(apply(B3,v)==0 for v in nw)
    rows.append([h,sum(i==p[i] for i in X),len(G&{F[a] for a in G}),sum(F[a]==a for a in S),sum(F[a]==a for a in C),rank(nz),rank(nk),rank(B3+nz)-r,rank(nw)])
save('actions','h fixX G_overlap fixS fixC N_D2 N_kernel N_E2 N_E3',rows)
save('permutations','h '+' '.join(map(str,X)),maps)
print(rows)
