from pathlib import Path
import json,re,zipfile,itertools,struct,zlib
from collections import Counter
root=Path(__file__).resolve().parents[3]
paths={int(x['id'][1:]):root/x['source_files'][0]['path'] for x in json.loads((root/'catalog/registry.json').read_bytes())['artifacts'] if x['id'].startswith('A') and x['source_files']}
C=itertools.combinations
rows=['1'+''.join(a) for a in C('2345678',3)]
def orth(x,y):return len(set(x)&set(y))==2
fixed=['1357','1368','1234'];rest=[x for x in rows if all(orth(x,y) for y in fixed)]
solutions=[q for q in C(rest,4) if all(orth(x,y) for x,y in C(q,2))]
assert len(rows)==35 and len(rest)==8 and len(solutions)==2
print(solutions)
for q in solutions:
 assert all(x in paths[46].read_text('utf8') for x in q)
print([[2*(4-len(set(x)&set(y))) for x in solutions[0]] for y in solutions[1]])
