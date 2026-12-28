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
