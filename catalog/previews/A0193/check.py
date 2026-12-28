from pathlib import Path
import json,zipfile,re,csv,itertools as it
root=Path(__file__).resolve().parents[3]
files={a['id']:root/a['source_files'][0]['path'] for a in json.loads((root/'catalog/registry.json').read_bytes())['artifacts'] if a['id'] in ('A0191','A0193','A0177')}
z=zipfile.ZipFile(files['A0193'])
rows=z.read('sources/09-markdown-1-.md').decode('utf8').splitlines()
M={re.findall('[А-Я]{3}',l)[0]:re.findall(r'\b[ЧБ][ИЭСЛ]\b',l) for l in rows[5:24] if re.search("[А-Я]{3}",l)}
B={re.findall('[А-Я]{3}',l)[0]:list(map(int,re.findall('[01]',l))) for l in rows[27:43]}
assert len(M)==len(B)==16
G={t:tuple(m.index(a)+1 for a in M['ИЛЭ']) for t,m in M.items()}
X=set(range(1,9))
def norm(b):return tuple(sorted(b if 1 in b else X-b))
O={frozenset(norm({g[i-1] for i in b}) for g in G.values()) for b in it.combinations(X,4)}
assert sorted(map(len,O))==[1,1,1,2,2,4,4,4,8,8]
print([next(iter(o)) for o in O if len(o)==1])
names={g:t for t,g in G.items()}
acts=[{t:names[tuple(g[i-1] for i in h)] for t,h in G.items()} for g in G.values()]
for n in (1,2,3):
    parts=set()
    for cols in it.combinations(range(1,16),n):
        blocks={}
        for t,b in B.items(): blocks.setdefault(tuple(b[j] for j in cols),set()).add(t)
        if len(blocks)==2**n: parts.add(frozenset(map(frozenset,blocks.values())))
    print(len(parts),sum(all(frozenset(act[t] for t in block) in part for act in acts for block in part) for part in parts))
