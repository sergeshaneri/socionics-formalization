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
assert norm(49)==norm(213)
E=['1348','1568','1245','1236'];C=['1456','1267','1258','1478']
def truth(m,k,c):return frozenset(t for t,v in m.items() if set(img(v,k))<=set(c))
def pairs(n):return map(''.join,itertools.combinations(F,n))
rows=[l for l in read(src(49)).splitlines() if l.startswith('| **') and 'subseteq' in l]
assert len(rows)==32
for l in rows:
 q=frozenset(l.split('**')[1].split());sol={(a+b,E[int(i)-4]) for a,b,i in re.findall(r'(\d),(\d).*?e_(\d)',l)}
 assert len(sol)==2 and sol=={(k,c) for k in pairs(2) for c in E if truth(Y,k,c)==q}
 for k,c in sol:
  u={img(X[t],c) for t in q};assert len(u)==2 and set.intersection(*map(set,u))==set(k)
 assert all(len({img(X[t],p) for t in q})>1 for p in pairs(4))
print('64 exact')
for j,m in enumerate([Y,X]):
 pool=collections.defaultdict(set)
 for n in [2,3,4]:
  for k in pairs(2):
   for c in pairs(n):pool[truth(m,k,c)].add((k,c))
 blocks=read(src(52)).split('#### ')[1:][32*j:32*j+32];assert len(blocks)==32
 for block in blocks:
  q=frozenset(re.findall('[А-Я]{3}',block.splitlines()[0]));sol=set()
  for l in block.splitlines():
   if not l.startswith('\\psi_T') or '&' not in l:continue
   i,s=re.search(r'[ec]_(\d)\^([+-])',l).groups();c=[E,C][j][int(i)-4]
   if s=='-':c=''.join(sorted(set(F)-set(c)))
   k=''.join(str(A.index(a)+1) for a in re.findall('[ЧБ][ИСЭЛ]',l)) if j else ''.join(re.findall('[1-8]',l.split('&')[0])[1:]);sol.add((''.join(sorted(k)),c))
  assert len(sol)==4 and sol==pool[q],(q,sol,pool[q])
 print('128 exact',j)
