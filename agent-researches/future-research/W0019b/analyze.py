from itertools import combinations, combinations_with_replacement, product
from collections import Counter
from math import factorial, prod, comb
from pathlib import Path
import csv

lines = Path(__file__).with_name('primary.md').read_text().splitlines()
def row(n):
    return [s.strip(' *\\') for s in lines[n-1].strip().split('|')[1:-1]]

M = {row(i)[0]:tuple(row(i)[1:]) for i in range(6,25) if row(i)[0]}
F = tuple(range(8))
O,E = F[::2],F[1::2]
P = [int(x[0])-1 for x in row(72)[1:]]
G = [tuple(int(row(i)[1+P.index(j)])-1 for j in F) for i in range(74,90)]
names = [row(i)[0] for i in range(74,90)]
def mul(g,h):
    return G.index(tuple(G[g][i] for i in G[h]))
def delta(x,y):
    return G.index(tuple(M[y].index(a) for a in M[x]))
def d(x,y,S=F):
    return sum(M[x][i]!=M[y][i] for i in S)
def candidates(obs,budget):
    return {x for x,m in M.items() if sum(m[i-1]!=a for i,a in obs.items())<=budget}
def pairs(a,b,allowed=range(16)):
    return Counter(delta(x,y) for x in a for y in b if delta(x,y) in allowed)
def write(file,fields,rows):
    with open(file+'.csv','w',encoding='utf8',newline='') as stream:
        writer=csv.writer(stream,lineterminator='\n')
        writer.writerow(fields.split())
        writer.writerows(rows)

def subgroups():
    todo=[frozenset([0])]
    for H in todo:
        for i in range(16):
            K=set(H)|{i}
            while True:
                L=K|{mul(x,y) for x in K for y in K}
                if K==L: break
                K=L
            if K not in todo: todo.append(frozenset(K))
    return sorted(todo,key=lambda H:(len(H),sorted(H)))

def masks():
    for k in range(9):
        for S in combinations(F,k):
            a=len(set(S)&set(O))
            yield ''.join(str(i+1) for i in S),a,k-a,len({tuple(m[i] for i in S) for m in M.values()}),min(d(x,y,S) for x,y in combinations(M,2))

def votes(S,k):
    blocks=list(dict.fromkeys(tuple(m[i] for i in S) for m in M.values()))
    labels=[blocks.index(tuple(m[i] for i in S)) for m in M.values()]
    for seq in combinations_with_replacement(range(len(blocks)),k):
        counts=Counter(seq)
        yield tuple(counts[i] for i in labels),factorial(k)//prod(map(factorial,counts.values()))

def lists(a,b):
    # For one fixed mask, weight each pair of vote histograms by word count.
    total=Counter()
    for (u,p),(v,q) in product(votes(O,a),votes(E,b)):
        hist=Counter(a+b-i-j for i,j in zip(u,v))
        n=0
        for t in range(a+b+1):
            n+=hist[t]
            total[t,n,hist[t]]+=p*q
    for (t,n,h),w in sorted(total.items()):
        yield a,b,t,n,h,w,w*h

def subgroup_rows():
    for H in subgroups():
        counts=Counter(8-sum(i==j for i,j in enumerate(G[g])) for g in H if g)
        yield ''.join('%X'%i for i in sorted(H)),len(H),counts[4],counts[8],min(counts,default='inf')

if __name__=='__main__':
    write('pairs','source target id relation distance',((x,y,'%X'%delta(x,y),names[delta(x,y)],d(x,y)) for x,y in product(M,repeat=2)))
    write('masks','functions a b projections distance',masks())
    write('subgroups','members size n4 n8 distance',subgroup_rows())
    write('lists','a b t within exact words events',(r for a,b in product(range(5),repeat=2) for r in lists(a,b)))

def pair_distance(R,a,b,c,e,relation_only=False):
    # For each source move g, the target move is s g r^{-1}.
    inv={r: G.index(tuple(G[r].index(i) for i in F)) for r in R}
    def cost(g,u,v):
        return {0:0,6:u,12:v}.get(g,u+v)
    return min((cost(g,a,b)+cost(h,c,e)
               for g in range(16) for r in R for s in R
               for h in [mul(s,mul(g,inv[r]))] if (s!=r if relation_only else g or h)),default=float("inf"))
