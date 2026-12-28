from pathlib import Path
import re,json,itertools as it
root=Path(__file__).resolve().parents[3]
text=(root/'sources/primary/markdown таблицы.md').read_text('utf8')
M={}
for line in text.splitlines():
    a=re.findall('[А-ЯЁ]{2,3}',line)
    if len(a)==9 and len(a[0])==3 and len(set(a[1:]))==8:
        M.setdefault(a[0],a[1:])
    if len(M)==16: break
assert len(M)==16 and all(set(m)==set(M['ИЛЭ']) for m in M.values())
def image(t,A):return ''.join(sorted(str(M[t].index(a)+1) for a in A.split()))
def pre(t,k):return {M[t][int(i)-1] for i in k}
def hits(k,E):return {t for t in M if pre(t,k)<=set(E.split())}
import zipfile,csv,hashlib
z=zipfile.ZipFile(root/'agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-28-classification-status.zip')
def data(n):return z.read('2026-09-28-classification-status/'+n)
rows=list(csv.DictReader(data('results/all_140_tetrads.csv').decode().splitlines()))
assert len(rows)==140
def mul(p,q):return tuple(p[i-1] for i in q)
def close(S):
    while True:
        U=S|{mul(p,q) for p in S for q in S}
        if U==S:return S
        S=U
def trans(t,b):return tuple(M[t].index(a)+1 for a in M[b])
assert z.testzip() is None
manifest=data('CHECKSUMS.sha256').decode().splitlines()
for line in manifest:
    h,n=line.split(None,1);assert hashlib.sha256(data(n)).hexdigest()==h
assert data('2026-09-28-classification-status.md')==(root/'agent-researches/vospolnenie_issledovaniy_2026-12-13/2026-09-28-classification-status.md').read_bytes()
P={x['id']:tuple(x['images']) for x in json.loads(data('baseline-results/permutations.json'))}
H={x['id']:{P[i] for i in x['elements']} for x in json.loads(data('baseline-results/subgroups.json'))}
G={};local=[]
for r in rows:
    i=int(r['number']);S={trans(t,r['anchor']) for t in r['types'].split('; ')};B=close(S)
    assert B==H[r['H_B']];local.append(len(B));G.setdefault(i,set()).update(B)
for r in rows:assert close(G[int(r['number'])])==H[r['H_partition']]
f=json.loads(data('results/nality_fiber_product.json'))['rows'];pairs=set()
for r in f:
    p=P[r['relation_id']];u,v=r['first_coordinates'],r['second_coordinates'];pairs.add((tuple(u),tuple(v)))
    assert u[0]==v[0] and list(p[::2])==r['on_first'] and list(p[1::2])==r['on_second']
assert len(pairs)==8 and {P[r['relation_id']] for r in f}==H['H29']==close(G[12])
print(len(manifest),local.count(4),len(G),sum(len(close(g))==4 for g in G.values()))
