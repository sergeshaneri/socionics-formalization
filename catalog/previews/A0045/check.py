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
for j,a,b,f in [(2,'ЧИ БС','ЧС БИ','1458'),(6,'ЧЛ БЭ','ЧЭ БЛ','1458'),(3,'ЧИ БИ','БС ЧС','1278'),(7,'ЧЛ БЛ','ЧЭ БЭ','1278'),(12,'ЧИ БС','ЧС БИ','1256'),(8,'ЧЭ БЛ','ЧЛ БЭ','1256'),(13,'ЧИ БИ','БС ЧС','1467'),(9,'ЧЭ БЭ','ЧЛ БЛ','1467')]:
 for t in M:
    for x in (a+' '+b).split():assert (str(pos(t,x)) in f)==((x in a)==T[t][j]),(j,t,x)
for j,a,f in [(1,'ЧИ ЧЭ ЧЛ ЧС','1368'),(14,'ЧИ БС ЧС БИ','1357'),(15,'ЧИ БЛ ЧС БЭ','1234')]:
 for t in M:
    for x in M[t]:assert (str(pos(t,x)) in f)==((x in a)==T[t][j]),(j,t,x)
print('384 + 512')
