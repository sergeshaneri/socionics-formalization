from compute import *
for name,S in cases.items():
    maxima=sorted(x for x in S if not any(x!=y and x&y==x for y in S))
    faces=set()
    for i in range(len(pairs)):
        a=[x for x in maxima if x>>i&1]
        for j in range(1,len(a)+1):
            faces.update(combinations(a,j))
    L=[sorted(a for a in faces if len(a)==j) for j in range(1,max(map(len,faces))+1)]
    f,r,b,e=stats(L)
    _,_,betti,chi=stats(chains(closure(S)))
    assert e==chi and b+[0]*len(betti)==betti+[0]*len(b)
    print(name,f,r,b,e)
    if name not in ('R','RT'): continue
    for i in [2,3]:
        if not b[i]: continue
        ix={a:j for j,a in enumerate(L[i])}
        piv={}
        def reduce_vector(x):
            while x and x.bit_length() in piv: x ^= piv[x.bit_length()]
            return x
        for v in boundary(L,i+1):
            x=reduce_vector(v)
            if x:piv[x.bit_length()]=x
        for a in combinations(maxima,i+2):
            if a in faces:continue
            sub=list(combinations(a,i+1))
            if all(s in ix for s in sub) and reduce_vector(sum(1<<ix[s] for s in sub)):
                print('minimal',i,[format(sum(1<<j for j in X if j==0 or (v>>(j-1))&1),'04x') for v in a])
                break
        else:print('no simplex boundary',i)
