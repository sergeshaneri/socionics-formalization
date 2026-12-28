from pathlib import Path
from collections import Counter
from zipfile import ZipFile
from itertools import combinations, permutations, product
import re, json, hashlib, io, csv, gzip
here = Path(__file__).resolve().parent
root = here.parents[2]
src = root / 'agent-researches'
primary = root / 'sources/primary/markdown таблицы.md'
z=ZipFile(src/'arp_tables_with_captions.zip')
assert z.testzip() is None
prefix='arp_tables_with_captions/'
raw=(src/'manifest.csv').read_bytes()
assert raw==z.read(prefix+'manifest.csv')
rows=list(csv.DictReader(io.StringIO(raw.decode('utf-8-sig'))))
assert len(rows)==82
assert [int(x['block_index']) for x in rows]==sorted({int(x['block_index']) for x in rows})
for i,x in enumerate(rows,1):
    assert int(x['seq'])==i and x['file']==f'table_{i:03}.png'
    assert z.read(prefix+x['file'])[1:4]==b'PNG'
hist=Counter((bool(x['prev_captions']),bool(x['next_captions'])) for x in rows)
assert hist=={(True,True):64,(True,False):8,(False,True):10}
print(hist,[(x['seq'],x['block_index']) for x in rows[:4]+[rows[79]]])
text=primary.read_text(encoding='utf8')

I = 'ЧИ БС ЧЭ БЛ ЧЛ БЭ ЧС БИ'.split()
M, B, A, F = {}, {}, {}, {}
for line in text.replace('\\','').replace('*','').splitlines():
    if not line.startswith('|'): continue
    t,*v = [x.strip() for x in line.split('|')[1:-1]]
    if len(v)==8 and set(v)==set(I): M[t]={a:v.index(a)+1 for a in I}
    if len(v)==16 and set(v)<={'0','1'} and t in M: B[t]=list(map(int,v))
    if len(v)==8 and set(v)<={'+','-'}:
        if t in I: A[t]=v
        elif '(' in t: F[int(t.split('(')[1][0])]=v
assert len(M)==len(B)==16 and len(A)==len(F)==8
for t,m in M.items():
    assert ({m[a] for a in 'ЧИ БЛ БЭ ЧС'.split()}=={1,2,3,4})==B[t][15]
    seq=[[{1,7},{2,8},{3,5},{4,6}].index({m['Ч'+a],m['Б'+a]}) for a in 'ИЛСЭ']
    assert seq==[(seq[0]+i*(2*B[t][10]-1))%4 for i in range(4)]
print(M['ИЛЭ'])
