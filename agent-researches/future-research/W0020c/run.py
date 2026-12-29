"""Run from package directory with Python 3.9+."""
from itertools import product,combinations
from collections import Counter
import csv,sys
from pathlib import Path
out=Path(sys.argv[1] if len(sys.argv)>1 else 'results')
out.mkdir(exist_ok=True)
def write(name,fields,rows):
    with (out/(name+'.csv')).open('w',encoding='utf8',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(fields.split())
        w.writerows(rows)
def read(file):
    return list(csv.reader(open('input/'+file+'.csv',encoding='utf8')))
def md(file):
    return [[x.strip() for x in l.replace('\\','').replace('*','').split('|')[1:-1]]
            for l in Path('input/'+file+'.md').read_text(encoding='utf8').splitlines() if l.startswith('|')]
T,C=md('tables'),md('catalog')
fields,*points=read('points')
_,*rows=read('classes')
names,tim,perm=zip(*(r[:3] for r in points))
G=range(16)
B=[tuple(map(int,r[3:])) for r in points]
models={r[0]:r[1:] for r in T if len(r)==9 and r[0] in tim}
assert fields[3:]==next(r[2:] for r in T if len(r)==17 and r[0]=='ТИМ')
P=[tuple(models[t].index(a) for a in models['ИЛЭ']) for t in tim]
i=next(i for i,r in enumerate(T) if r[0]=='ИТО')
cols=[int(a[0]) for a in T[i][1:]]
for x in G:
    assert B[x]==tuple(map(int,next(r[2:] for r in T if len(r)==17 and r[0]==tim[x])))
    assert perm[x]==''.join(str(j+1) for j in P[x])
    label,*v=T[i+2+x]
    assert [names[x],label] in [r[:2] for r in C if len(r)==4]
    assert P[x]==tuple(int(v[cols.index(j)])-1 for j in range(1,9))
M=[[P.index(tuple(p[k] for k in q)) for q in P] for p in P]
def gen(S):
    h={0}
    while True:
        k=h|{M[x][y] for x in h for y in S}
        if k==h:return frozenset(h)
        h=k
V=range(35)
def N(i):return f'H{i:02}'
H=[]
for i,row in enumerate(rows):
    assert row[0]==N(i) and row[1]==next(r[2] for r in C if r[0]==N(i))
    h=gen([names.index(a) for a in row[1].split(', ')])
    assert h=={names.index(a) for a in row[6].split()}
    H.append(h)
assert len(set(H))==35 and all(gen(h|{x}) in H for h in H for x in G)
R=[len(h).bit_length()-1 for h in H]
le={(i,j) for i in V for j in V if H[i]<=H[j]}
E={(i,j) for i,j in le if R[i]+1==R[j]}
write('covers','lower upper',[(N(i),N(j)) for i,j in sorted(E)])
def iso(U,W):
    # Directed Hasse graph. Each branch fixes one vertex bijectively.
    def key(x,S):
        return (sum((y,x) in E for y in S),sum((x,y) in E for y in S))
    choices={x:[y for y in W if key(x,U)==key(y,W)] for x in U}
    order=[]
    while len(order)<len(U):
        order.append(min(set(U)-set(order),key=lambda x:(len(choices[x]),-sum((x,y) in E or (y,x) in E for y in order),x)))
    f={}
    def rec():
        if len(f)==len(U):
            yield dict(f)
            return
        x=order[len(f)]
        for y in choices[x]:
            if y not in f.values() and all(((x,a) in E)==((y,b) in E) and ((a,x) in E)==((b,y) in E) for a,b in f.items()):
                f[x]=y
                yield from rec()
                del f[x]
    if len(U)==len(W):yield from rec()
L={tuple(f[i] for i in V) for f in iso(V,V)}
def basis(r,s,t):
    return tuple(M[M[a][b]][c] for a,b,c in product([0,r,M[r][r],M[M[r][r]][r]],[0,s],[0,t]))
base=basis(*map(names.index,['ЗКп','АК','ДУ']))
assert len(set(base))==16
A={}
for b in product(G,repeat=3):
    q=basis(*b)
    if len(set(q))!=16:continue
    p=tuple(q[base.index(x)] for x in G)
    if all(p[M[x][y]]==M[p[x]][p[y]] for x,y in product(G,repeat=2)):
        A[p]=tuple(H.index({p[x] for x in h}) for h in H)
assert len(A)==64 and set(A.values())==L and len(L)==64
def fmt(xs):return ' '.join(map(N,xs))
def col(p,j):
    return tuple(B[p[x]][j] for x in G)
columns=[col(G,j) for j in range(15)]
def arp(p):return [columns.index(c)+1 if c in columns else '-' for c in (col(p,j) for j in range(15))]
write('actions','ITO_images H_images ARP_pullback',((' '.join(names[x] for x in p),fmt(f),' '.join(map(str,arp(p)))) for p,f in sorted(A.items())))
print('ARP',Counter(15-arp(p).count('-') for p in A))
I={};mu={};chains={};types={};examples={}
for i,j in sorted(le,key=lambda a:(R[a[1]]-R[a[0]],a)):
    S=I[i,j]=tuple(k for k in V if (i,k) in le and (k,j) in le)
    mu[i,j]=1 if i==j else -sum(mu[i,k] for k in S if k!=j)
    chains[i,j]=1 if i==j else sum(chains[i,k] for k in S if (k,j) in E)
    t=next((k for k,u in examples.items() if next(iso(S,I[u]),None)),len(examples)+1)
    examples.setdefault(t,(i,j))
    types[i,j]=t
def orbit(i,j):return min((f[i],f[j]) for f in L)
write('intervals','lower upper type mu chains pair_orbit vertices',((N(i),N(j),types[i,j],mu[i,j],chains[i,j],fmt(orbit(i,j)),fmt(I[i,j])) for i,j in sorted(le)))
for t,u in examples.items():
    i,j=u
    print(t,u,[sum(R[k]==r for k in I[u]) for r in range(R[i],R[j]+1)],mu[u],chains[u],list(types.values()).count(t),len({orbit(*v) for v in le if types[v]==t}))
def profile(i):
    return (R[i],sum((j,i) in E for j in V),sum((i,j) in E for j in V),sum((i,j) in le and R[j]==3 for j in V))
for i in V:
    if min(f[i] for f in L)==i:print(N(i),profile(i),types[0,i],types[i,34],fmt(sorted({f[i] for f in L})))
def partition(h,p):
    return frozenset(frozenset(p[M[x][y]] for y in h) for x in G)
parts=[partition(h,G) for h in H]
def flips():
    for a in G:
        p=tuple(B.index(tuple(int(i==j) for i,j in zip(b,B[a]))) for b in B)
        Q=[partition(h,p) for h in H]
        f=[parts.index(q) if q in parts else None for q in Q]
        print(tim[a],f.count(None),[(i,j) for i,j in enumerate(f) if j!=None and i<j])
        yield tim[a],' '.join(N(x) if x!=None else '-' for x in f)
write('flips','image_ILE partition_images',flips())
print(Counter(R[i] for i,j in E),Counter(mu.values()))
def rep(U,i):return min(f[i] for f in U)
family={f for p,f in A.items() if '-' not in arp(p)}
kernel={f for f in L if all(f[j]==j for j in range(27,34))}
marked={f for f in kernel if f[1]==1}
assert family=={f for f in L if f[27]==27}
assert len(kernel)==8 and len(marked)==4
def invariant(i):
    return R[i],types[0,i],types[i,34],sum((j,i) in le and R[j]==1 and profile(j)[2]==5 for j in V)
write('vertices','H down up bottom_type top_type central_other_atoms Aut ARP_family seven seven_DU',((N(i),*profile(i)[1:3],*invariant(i)[1:],*(N(rep(U,i)) for U in [L,family,kernel,marked])) for i in V))
def bases():
    for k in range(1,5):
        sets=[b for b in combinations(V,k) if sum(all(f[i]==i for i in b) for f in L)==1]
        print('base',k,len(sets),Counter(tuple(R[i] for i in b) for b in sets))
        if sets:return [(fmt(b),) for b in sets]
write('bases','pointwise_base',bases())
