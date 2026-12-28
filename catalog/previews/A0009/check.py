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
assert tuple(fig[1]['mapping'])==transition('ЭИЭ','ИЛЭ')
B=lambda a,b:int(fig[0]['cells'][a][b])
for a in range(8):
    for b in range(8):
        assert B(a,b)==((a&1)&(b>>1))
        for c in range(8):assert B(a,b)^B(a^b,c)==B(b,c)^B(a,b^c)
print("A0009 OK")
