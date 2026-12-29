from run import *
import re
assert __debug__
assert len(le)==209 and len(E)==88
assert E=={(i,j) for i,j in le if i!=j and len(I[i,j])==2}
assert all(sum(mu[k,j] for k in I[i,j])==(i==j) for i,j in le)
assert Counter(types.values())==dict(enumerate([35,88,39,28,3,9,6,1],1))
assert len({orbit(*u) for u in le})==54 and chains[0,34]==75
assert all((invariant(i)==invariant(j))==(rep(L,i)==rep(L,j))==(rows[i][3]==rows[j][3]) for i,j in product(V,repeat=2))
assert all((rep(marked,i)==rep(marked,j))==(rows[i][4]==rows[j][4]) for i,j in product(V,repeat=2))
assert len({rep(family,i) for i in V})==16
assert Counter(tuple(int(x[1:]) for x in r[1].split()) for r in list(csv.reader(open(out/'flips.csv',encoding='utf8')))[1:])==Counter({tuple(V):8,tuple({2:6,6:2,3:7,7:3,12:14,14:12,18:19,19:18}.get(i,i) for i in V):8})
def cross(file,d):
    return {r[0]:H.index({d[x.strip()] for x in r[-1].split(';')}) for r in read(file)[1:]}
d={r[1]:names.index(r[0]) for r in C if len(r)==4 and r[0] in names}
a=cross('pass',d)
assert E=={(a[i],a[j]) for i,j in re.findall(r'S(\d+) -> S(\d+)',Path('input/pass.dot').read_text())}
for x,y in [('Зеркало','Зеркальные'),('Мираж','Миражные'),('Погашение','ПП'),('Заказчик → подзаказный','Прием Заказа'),('Подзаказный → заказчик','Передача Заказа'),('Ревизор → подревизный','Прием Контроля'),('Подревизный → ревизор','Передача Контроля')]:d[x]=d[y]
b=cross('subgroups_35',d)
assert E=={(b[i],b[j]) for i,j in read('subgroup_lattice_cover_edges')[1:]}
c={r[0]:H.index({tim.index(x) for x in r[2].split()}) for r in read('objects')[1:]}
assert le=={(c[r[0]],c[r[1]]) for r in read('pairs')[1:] if r[3]=='1'}
write('crosswalk','A0059 A0116 A0242 A0030',((next(x for x in a if a[x]==i),next(x for x in b if b[x]==i),next(x for x in c if c[x]==i),N(i)) for i in V))
print('OK')
r,s,t=map(names.index,['ЗКп','АК','ДУ'])
assert M[s][s]==M[t][t]==0 and M[r][r]==names.index('СЭ')
assert M[M[r][r]][M[r][r]]==0 and M[M[s][r]][s]==M[M[r][r]][r]
assert all(M[t][x]==M[x][t] for x in G)
assert len({(types[0,i],types[i,34]) for i in V})==11
assert len(list(csv.reader(open(out/'bases.csv'))))==545
assert all(sum(mu[i,k] for k in I[i,j])==(i==j) for i,j in le)
assert Counter(arp(p).count('-') for p in A)=={0:32,8:32}
assert all({j for j in range(15) if arp(p)[j]!='-'}=={j for j in range(15) if {x for x in G if B[x][j]} in H} for p in A if '-' in arp(p))
print('All checks passed')
