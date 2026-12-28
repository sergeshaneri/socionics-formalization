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
blocks=[{1,7},{2,8},{3,5},{4,6}];freq=Counter()
for t in M:
 seq=[blocks.index(image(t,a)) for a in ['ЧИ БИ','ЧЛ БЛ','БС ЧС','ЧЭ БЭ']]
 step=1 if T[t][10] else -1
 assert seq==[(seq[0]+step*k)%4 for k in range(4)]
 freq[seq[0],step]+=1
 if t in ['ИЛЭ','СЭИ','ЛИИ']:print(t,seq)
print(freq);assert len(freq)==8 and set(freq.values())=={2}
