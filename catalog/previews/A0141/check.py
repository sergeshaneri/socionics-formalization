from pathlib import Path
from itertools import combinations, permutations, product
from collections import Counter
import json, zipfile
root=Path(__file__).resolve().parents[3]
def j(name='verification-results.json'):
    with zipfile.ZipFile(root / ARCHIVE) as f:
        return json.loads(f.read(name))
ARCHIVE='agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-11-20_mathematical-socionics-verification.zip'
from math import factorial,comb,prod
for n in range(2,5):
 N=2**n; C=factorial(N-1)//prod(N-2**i for i in range(n));print(N,C,C*(N-1)//(comb(N,N//2)//2))
M=[m for m in range(0,65536,2) if m.bit_count()==8]
L=[sum(all(sum((m>>x)&1 for x in range(t,16,2**i))==8>>i for t in range(2**i)) for m in M) for i in range(4)]
assert L==[6435,2450,648,128] and prod(L)==factorial(15)
print(L,prod(L)//24,prod(L)//4//840)
