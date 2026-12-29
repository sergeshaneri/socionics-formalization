"""Run with python3 verify.py, Python >= 3.10, no dependencies."""
from pathlib import Path
from unittest import TestCase

root = Path(__file__).resolve().parent
N = range(16)
labels = 'ИЛЭ СЭИ ЭСЭ ЛИИ ЭИЭ ЛСИ СЛЭ ИЭИ ЛИЭ ЭСИ СЭЭ ИЛИ ИЭЭ СЛИ ЛСЭ ЭИИ'.split()
check = TestCase()

def load(i):
    lines = [s.split() for s in (root / f'data/t{i}.txt').read_text(encoding='utf8').splitlines()]
    check.assertEqual([r[0] for r in lines], labels)
    for r in lines:
        check.assertEqual(len(r), 3 if i == 3 else 2)
        check.assertEqual(len(r[1]), 15 + (i == 4))
        check.assertTrue(set(r[1]) <= set('+-'))
    return list(zip(*(r[1] for r in lines)))

def sylvester():
    rows = ['+']
    for _ in range(4):
        rows = [r+r for r in rows] + [r+r.translate(str.maketrans('+-','-+')) for r in rows]
    return list(zip(*rows))

def product(a,b):
    return tuple('+' if x==y else '-' for x,y in zip(a,b))

def audit():
    H = sylvester()
    a,b,c,d = map(load,range(1,5))
    check.assertEqual(H,d)
    for j in N:
        check.assertEqual(H[j],tuple('+-'[(j&r).bit_count()%2] for r in N))
        for k in N:
            v = product(d[j],d[k])
            check.assertEqual(v,d[j^k])
            check.assertEqual(v.count('+'),16 if j==k else 8)
    def distance(x,y):
        return sum(u!=v for u,v in zip(x,y))
    perm = []
    for col in a:
        ds = [distance(col,h) for h in H]
        check.assertEqual(ds.count(min(ds)),1)
        perm.append(ds.index(min(ds)))
    check.assertEqual(perm,[1,12,5,13,4,11,6,14,8,9,3,15,7,10,2])
    print("T1 -> j",perm)
    print("j=1..15 -> T1",[perm.index(i)+1 for i in range(1,16)])
    for i,(cols,order) in enumerate([(a,perm),(b,range(1,16)),(c,range(15)),(d,N)],1):
        diff = [(r+1,k+1,x[r],H[j][r]) for k,(x,j) in enumerate(zip(cols,order))
                for r in N if x[r]!=H[j][r]]
        print(f'T{i}: {16*len(cols)-len(diff)}/{16*len(cols)}',diff)
        check.assertEqual([(r,k) for r,k,_,_ in diff],
            {1:[(6,k) for k in (6,8,12,14)],2:[(2,k) for k in (1,2,5,6,9,10,13,14)]}.get(i,[]))
    print("OK: 256 XOR products and 256 scalar products")

if __name__ == '__main__':
    audit()
