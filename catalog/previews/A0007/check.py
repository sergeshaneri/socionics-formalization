from pathlib import Path
import json,re
root=Path(__file__).resolve().parents[3]
primary=root/'sources/primary'
raw=(primary/'markdown таблицы.md').read_text('utf8').replace('*','').replace(chr(92),'').splitlines()
def rows(start):
    for line in raw[start-1:start+(18 if start==6 else 15)]:
        name,*v=map(str.strip,line.strip().strip('|').split('|'))
        if name:yield name,v
M=dict(rows(6))
T=dict(rows(28))
assert len(M)==len(T)==16 and all(sorted(v)==sorted(M['ИЛЭ']) for v in M.values())
def transition(a,b):return tuple(M[b].index(i) for i in M[a])
def mul(a,b):return tuple(a[j] for j in b)
order=[1,5,6,2,8,4,3,7]
rels={k:tuple(int(v[order.index(j)])-1 for j in range(1,9)) for k,v in rows(74)}
for role,name in [('Заказа','ЭИЭ'),('Контроля','ЛСИ')]:
    assert transition('ИЛЭ',name)==rels['Прием '+role]
    assert transition(name,'ИЛЭ')==rels['Передача '+role]
C={k:int(''.join(str(1-int(v[j-1])) for j in (2,4,8,15)),2) for k,v in T.items()}
P={C[k]:transition(k,'ИЛЭ') for k in M}
G={C[k]:transition('ИЛЭ',k) for k in M}
assert len(P)==16 and set(G.values())==set(rels.values())
def beta(x,y):return (x&1)&((y>>2)^(y>>1))
def op(x,y):return x^y^(6*beta(x,y))
V=range(16)
for a,x in C.items():
    for b,y in C.items():
        assert mul(P[x],P[y])==P[op(x,y)]
        assert mul(G[x],G[y])==G[op(y,x)]
        assert transition(b,a)==P[op(op(x,6*beta(x,x)),y)]
        for u in V:
            assert op(op(x,y),u)==op(x,op(y,u))
            assert op(x,y^u)==op(x,y)^x^op(x,u)
            assert op(x^y,u)==op(x,u)^u^op(y,u)
assert sum(beta(x,y) for x in V for y in V)==64
assert sum(op(x,y)!=op(y,x) for x in V for y in V)==96
assert [x for x in V if op(x,x)]==[3,5,11,13]
assert op(1,4)==3 and op(4,1)==5
fig=json.loads(Path(__file__).with_name('content.json').read_text('utf8'))['figures']
import csv,zipfile,hashlib
with zipfile.ZipFile(root/'agent-researches/2026-09-07_reinin_relations_reproducible.zip') as z:
    assert z.testzip() is None
    manifest=json.loads(z.read('SHA256SUMS.json'))
    assert set(manifest)==set(z.namelist())-{'SHA256SUMS.json'}
    for n,h in manifest.items():assert hashlib.sha256(z.read(n)).hexdigest()==h
    def table(n):return list(csv.reader(z.read('research_work/tables/'+n+'.csv').decode('utf-8-sig').splitlines()))
    names=[]
    for j,k,*v in table('models')[1:]:
        assert int(j)==len(names) and M[k]==v
        names.append(k)
    for i,row in enumerate(table('cayley')[1:]):
        for j,val in enumerate(row[1:]):assert mul(G[C[names[i]]],G[C[names[j]]])==G[C[names[int(val)]]]
    for a,*vs in table('relative_operators')[1:]:
        for b,val in zip(names,vs,strict=True):assert transition(a,b)==G[C[names[int(val)]]]
assert tuple(fig[1]['mapping'])==transition('ИЛЭ','ЭИЭ')
with zipfile.ZipFile(root/'agent-researches/2026-09-07_reinin_relations_reproducible.zip') as z: tables={n:table(n) for n in ['cayley','relative_operators']}
ix=[0,10,12,6]
for j,n in enumerate(['cayley','relative_operators']):
    data=tables[n]
    assert fig[0]['cells'][4*j:4*j+4]==[[data[x+1][y+1] for y in ix] for x in ix]

print("A0007 OK")
