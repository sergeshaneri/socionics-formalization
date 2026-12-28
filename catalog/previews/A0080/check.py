from pathlib import Path
import ast, csv, json, zipfile
from itertools import combinations, product
from collections import Counter
here = Path(__file__).resolve().parent
fig = json.loads((here/'content.json').read_text('utf8'))['figures']
z = zipfile.ZipFile(here.parents[2]/'agent-researches'/'function-signs-formal-analysis.zip')
assert z.testzip() is None
def text(name):
    return z.read(next(k for k in z.namelist() if k.endswith(name))).decode('utf-8-sig')
def rows(name):
    return list(csv.DictReader(text(name+'.csv').splitlines()))
X = range(8)
def mul(g,h):
    return tuple(g[x] for x in h)
tables={}
for node in ast.parse(text('verify_function_signs.py')).body:
    if isinstance(node,ast.Assign) and isinstance(node.targets[0],ast.Name):
        key=node.targets[0].id
        if key in ('MODEL','R','COLS'): tables[key]=ast.literal_eval(node.value)
M,R,C=(tables[k] for k in ('MODEL','R','COLS'))
G={tuple(row.index(a) for a in M['ILE']):t for t,row in M.items()}
assert len(G)==16 and list(next(g for g,t in G.items() if t=='IEE'))==fig[0]['mapping']
chars=['V','N','T','D','P','Pr','Q']
def bit(t,k):return R[t][C.index(k)]
assert {k for k in C[1:] if all(bit(G[mul(g,h)],k)==(bit(t,k)==bit(u,k)) for g,t in G.items() for h,u in G.items())}==set(chars)
for a in M['ILE']:
    for x in X:
        t,u=[t for t,row in M.items() if row[x]==a]
        assert [bit(t,k)==bit(u,k) for k in chars]==[True]*3+[False]*4
for t,row in M.items():
    v,n,s,d,p,r,q=[bit(t,k) for k in chars]
    assert (s,p,r,q)==(v==n,d==v,d==n,d==s)
    if t in ('ILE','IEE'): assert [str(bit(t,k)) for k in chars]==fig[1]['cells'][int(t=='IEE')]
