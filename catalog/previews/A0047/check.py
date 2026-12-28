from pathlib import Path
import json,re,zipfile,itertools,struct,zlib
from collections import Counter
root=Path(__file__).resolve().parents[3]
paths={int(x['id'][1:]):root/x['source_files'][0]['path'] for x in json.loads((root/'catalog/registry.json').read_bytes())['artifacts'] if x['id'].startswith('A') and x['source_files']}
rows=[re.findall('[А-ЯЁ]+|[01]',l) for l in (root/'sources/primary/markdown таблицы.md').read_text('utf8').splitlines() if l.startswith('|')]
M={x[0]:x[1:] for x in rows if len(x)==9 and len(x[0])==3 and len(x[1])==2}
T={x[0]:list(map(int,x[1:])) for x in rows if len(x)==17 and x[0] in M and set(x[1:])<={'0','1'}}
assert len(M)==len(T)==16
def pos(t,a):return M[t].index(a)+1
def image(t,aa):return {pos(t,a) for a in aa.split()}
def rows_of(k):return [tuple(l.strip('|').split('|')[i].strip() for i in range(len(l.strip('|').split('|')))) for l in paths[k].read_text('utf8').splitlines() if re.match(r'^\| [DT]\d',l)]
assert rows_of(44)==rows_of(208)
Q={x[0]:set(x[1 if x[0].startswith('T') else 2].split()) for x in rows_of(44) if len(x)==4}
assert len(Q)==170 and all(q<=M.keys() for q in Q.values())
for x in rows_of(44):
 if len(x)==2:assert set(re.findall(r'\((\d),(\d)\)',x[1]))=={(str(pos(t,'ЧИ')),str(pos(t,'БЛ'))) for t in Q[x[0]]}
truth=set();counts=Counter()
for b in range(256):
 masks=[sum(1<<i for i,x in enumerate(m) if b>>M['ИЛЭ'].index(x)&1) for m in M.values()]
 for c in range(256):truth.add(frozenset(t for t,v in zip(M,masks) if v&c==v))
for k,q in Q.items():
 common=[x for x in truth if q<=x];closure=set.intersection(set(M),*common)
 counts[k[0],q in truth,len(closure)]+=1
 if closure==q and q not in truth:assert any(x&y==q for x,y in itertools.combinations(common,2))
print(len(truth),counts)
