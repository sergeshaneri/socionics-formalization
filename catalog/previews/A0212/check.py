from pathlib import Path
import re,json,zipfile,itertools,collections
root=Path(__file__).resolve().parents[3]
def read(p): return p.read_text(encoding='utf8')
def src(n):return root/next(a['source_files'][0]['path'] for a in json.loads(read(root/'catalog/registry.json'))['artifacts'] if a['id']=='A%04d'%n)
A='ЧИ БС ЧЭ БЛ ЧЛ БЭ ЧС БИ'.split()
M={};B={}
for line in read(root/'sources/primary/markdown таблицы.md').splitlines():
 v=re.findall('[А-Я]+|[01]',line)
 if v and len(v[0])==3:
  if len(v)==9 and set(v[1:])==set(A):M[v[0]]=v[1:]
  if len(v)==17 and set(v[1:])<=set('01'):B[v[0]]=list(map(int,v[1:]))
assert len(M)==len(B)==16
F='12345678'
X={t:''.join(str(m.index(a)+1) for a in A) for t,m in M.items()}
Y={t:''.join(str(A.index(a)+1) for a in m) for t,m in M.items()}
def img(m,s):return ''.join(sorted(m[int(i)-1] for i in s))
def norm(n):return re.sub(r'\s|(?<=-)-+','',read(src(n)))
assert norm(48)==norm(212)
names='Верт Бс/Пр Ит/Сн Дм/Ар +/- Ус/Уп Лг/Эт Вес/Сер Кн/Эм Пц/Рз ?/! Рс/Рш Тк/Ст Наль Таль'.split()
R=dict(zip(names,[8,7,15,2,10,5,13,1,9,6,14,3,11,4,12]))
lines=read(src(48)).splitlines()
TM={x.split('|')[3].strip():int(x.split('`')[1],2) for x in lines if x.startswith('| `') and '`' in x and len(x.split('`')[1])==4}
L=[]
for line in lines[66:101]:
 a,b=[re.split(' = | × ',x.strip()) for x in line.split('|')[2:4]]
 u,v,w=map(R.get,a);assert u==v^w and [u,v,w]==list(map(TM.get,b)),b
 assert all(sum(row[names.index(x)+1] for x in a)%2==1 for row in B.values())
 L.append(frozenset([u,v,w]))
assert len(set(L))==35
print([i for i,l in enumerate(L,1) if all(x%2==0 for x in l)])
