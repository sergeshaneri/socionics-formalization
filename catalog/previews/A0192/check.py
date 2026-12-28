from pathlib import Path
import json,zipfile,re,csv,itertools as it
root=Path(__file__).resolve().parents[3]
files={a['id']:root/a['source_files'][0]['path'] for a in json.loads((root/'catalog/registry.json').read_bytes())['artifacts'] if a['id'] in ('A0191','A0193','A0177')}
z=zipfile.ZipFile(files['A0191'])
rows=z.read('baseline/sources/09-markdown-1-.md').decode('utf8').splitlines()
M={re.findall('[А-Я]{3}',l)[0]:re.findall(r'\b[ЧБ][ИЭСЛ]\b',l) for l in rows[5:24] if re.search("[А-Я]{3}",l)}
B={re.findall('[А-Я]{3}',l)[0]:list(map(int,re.findall('[01]',l))) for l in rows[27:43]}
assert len(M)==len(B)==16
G={t:tuple(m.index(a)+1 for a in M['ИЛЭ']) for t,m in M.items()}
def bits(l): return [int(c=='+') for c in re.findall('[+-]',l)]
I={re.search('[ЧБ][ИЭСЛ]',l)[0]:bits(l) for l in rows[48:56]}
F={int(re.search('[1-8]',l)[0]):bits(l) for l in rows[61:69]}
def key(a,p):
    x,y=I[a],F[p]
    return (int(x[1]==y[1]),int(x[6]==y[6]),int(x[3]==y[3]))
valid={}; counts=[0]*4
for g in it.permutations(range(1,9)):
    v=[key(a,p) for a,p in zip(M['ИЛЭ'],g)]
    code=[]
    for j in range(4):
        vals={u[min(j,2)] for a,u in zip(M['ИЛЭ'],v) if j<2 or I[a][6]==3-j}
        if len(vals)!=1: break
        counts[j]+=1; code.append(vals.pop())
    else: valid[g]=code
assert valid=={G[t]:[b[j] for j in (1,14,3,7)] for t,b in B.items()}
assert all(tuple(g[i-1] for i in h) in valid for g in valid for h in valid)
print(counts,valid[G['ЭСЭ']],G['ЭСЭ'])
