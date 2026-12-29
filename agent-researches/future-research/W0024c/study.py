import csv,json,itertools as it
from collections import Counter
import numpy as np
from fractions import Fraction as F

def write(name,rows):
    with open(name+'.csv','w',encoding='utf8',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerows(rows)

def seq(xs):
    return ' '.join(map(str,xs))

def blocks(action,H):
    return tuple(sorted({tuple(sorted({action[h][i] for h in H})) for i in range(len(action[0]))}))

data=json.load(open('input.json'))
models=data['models']
base=models[0][1:]
rows=list(csv.DictReader(open('group.csv')))
names=[r['name'] for r in rows]
codes=[names.index(a[0]) for a in models]
G=[None]*16
for a,g in zip(models,codes):
    p=tuple(a.index(x)-1 for x in base)
    assert seq(x+1 for x in p)==rows[g]['permutation_1based']
    G[g]=p
L=[[G.index(tuple(p[i] for i in q)) for q in G] for p in G]
for i,r in enumerate(rows):
    assert seq(L[i])==r['products_by_code']
    assert all(L[i][j]==(i^j^(8 if i&2 and j&4 else 0)) for j in range(16))
def mul(h,k):
    return {L[i][j] for i in h for j in k}
def closure(h):
    while (u:=mul(h,h))!=h:
        h=u
    return tuple(sorted(h))
H=[(0,)]
for h in H:
    for x in range(16):
        k=closure(set(h)|{x})
        if k not in H: H.append(k)
key=lambda h:(len(h),h)
H.sort(key=key)
R=[]
for a in sorted([tuple(sorted(codes.index(x) for x in h)) for h in H],key=key):
    b=blocks(G,[codes[i] for i in a])
    if b not in R:R.append(b)
D=[tuple((i,) for i,x in enumerate(base) if dict((r[0],r[2:]) for r in data['signs'])[x][j]=='+') for j in range(7)]
def active(h,t):
    # scalar -I or element of order four kills invariants
    A={x&6 for x in h}
    if 6 in A or any((x>>3)^((x&1)*t) for x in h if x&6==0):return 0
    return max(A)
B=[blocks(G,h) for h in H]
T=[blocks(L,h) for h in H]
write('map',[['P','codes','R','axis_plus','axis_minus','X','regular']]+
      [[i,seq(h),R.index(B[i]),active(h,0),active(h,1),B[i],T[i]] for i,h in enumerate(H)])
def matrix(b,n):
    p=np.zeros((n,n),dtype=np.int64)
    for o in b:p[np.ix_(o,o)]=16//len(o)
    assert np.array_equal(p@p,16*p)
    return p
header=['P','Q','dim','p','q','angle0','angle45','angle90','PQP_zero','comm_zero','N']
def classify(a,b,n):
    P,Q=matrix(a,n),matrix(b,n)
    N=[[len(set(x)&set(y)) for y in b] for x in a]
    A=P@Q@P
    C=P@Q-Q@P
    assert not (A@(A-2048*np.eye(n,dtype='int64'))@(A-4096*np.eye(n,dtype='int64'))).any()
    assert not (C@C@C+128**2*C).any()
    m=F(int(-np.trace(C@C)),2*128**2)
    d=F(int(np.trace(A)),4096)-m/2
    assert d.denominator==m.denominator==1
    assert d+m/2==sum(F(N[i][j]**2,len(x)*len(y)) for i,x in enumerate(a) for j,y in enumerate(b))
    d,m=int(d),int(m)
    return [n,len(a),len(b),d,m,min(len(a),len(b))-d-m,n-d-m,n-2*m,json.dumps(N,separators=(',',':'))]
for action,parts in [('X',B),('regular',T)]:
    out=[header+['J','HK_size','active_t']]
    for i,j in it.combinations(range(len(H)),2):
        h,k=H[i],H[j]
        J=closure(set(h+k))
        ts=[t for t in (0,1) if {active(h,t),active(k,t)}=={2,4}]
        v=classify(parts[i],parts[j],8 if action=='X' else 16)
        assert v[3]==len(parts[H.index(J)]) and v[4]==len(ts)*(v[0]//8)
        assert (not ts)==(mul(h,k)==mul(k,h))
        out.append([i,j]+v+[H.index(J),len(mul(h,k)),seq(ts)])
    write(action,out)
    print(action,Counter(tuple(sorted(v[3:5]))+tuple(v[5:8]) for v in out[1:] if v[6]))
S={'D'+str(i+1):b for i,b in enumerate(D)}
S.update({'R'+str(i):b for i,b in enumerate(R)})
out=[header]
for i,j in it.combinations(S,2):
    out.append([i,j]+classify(S[i],S[j],8))
write('mixed',out)
write('systems',[['id','blocks']]+list(S.items()))
for kind in ['DD','DR','RR']:
    c=Counter(tuple(sorted(v[3:5]))+tuple(v[5:8]) for v in out[1:] if v[0][0]+v[1][0]==kind)
    print(kind,len(c),c)

# Contract proportional rows and columns, preserving edge weights.
def merge(N):
    groups={}
    for row in N:
        k=tuple(F(x,sum(row)) for x in row)
        groups[k]=[x+y for x,y in zip(row,groups.get(k,[0]*len(row)))]
    return list(groups.values())
def shape(N):
    A=merge(list(zip(*merge(N))))
    r,c=len(A),len(A[0])
    weights={x for row in A for x in row if x}
    assert len(weights)==1
    deg=sorted(sum(x>0 for x in row) for row in A+list(zip(*A)))
    if r==c==1:return 'edge'
    if r==c==4 and deg==[2]*8:return 'C8'
    assert sorted([r,c])==[2,3] and deg==[1,1,2,2,2]
    return 'P5'
for name,parts in [('X',B),('regular',T)]:
    counts=Counter()
    for i,j in it.combinations(range(len(H)),2):
        J=closure(set(H[i]+H[j]))
        forms=[]
        for W in parts[H.index(J)]:
            N=[[len(set(x)&set(y)) for y in parts[j] if y[0] in W]
               for x in parts[i] if x[0] in W]
            forms.append(shape(N))
        m=sum({active(H[i],t),active(H[j],t)}=={2,4} for t in (0,1))
        assert forms.count('P5')+2*forms.count('C8')==m*(1 if name=='X' else 2)
        counts[tuple(forms)]+=1
    print(name,counts)
for b in R:
    for o in b:
        if len(o)==4:assert any(set(o)=={x[0] for x in a} or set(o).isdisjoint(x[0] for x in a) for a in D)
summary=[['case','rank_low','rank_high','angle0','angle45','angle90','count','example']]
for name in ['regular','X','mixed']:
    groups={}
    for v in list(csv.reader(open(name+'.csv')))[1:]:
        kind=v[0][0]+v[1][0] if name=='mixed' else name
        k=(kind,*sorted(map(int,v[3:5])),*map(int,v[5:8]))
        groups.setdefault(k,[]).append(seq(v[:2]))
    summary.extend([*k,len(a),a[0]] for k,a in sorted(groups.items()))
write('classes',summary)
