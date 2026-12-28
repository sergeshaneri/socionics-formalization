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
parts=collections.defaultdict(list)
for a,b in itertools.combinations(M,2):parts[tuple(i for i in range(1,16) if B[a][i]==B[b][i])].append([a,b])
assert len(parts)==15 and all(len(v)==8 and len(k)==7 for k,v in parts.items())
def groups(fn):
 d=collections.defaultdict(list)
 for t,y in Y.items():d[fn(y)].append(t)
 assert list(d.values()) in parts.values()
 return d
sup=groups(lambda y:tuple(sorted(img(y,k) for k in ('24','156','378'))))
quasi=groups(lambda y:img(y,'18'))
def closure(a,b):return [t for t,x in X.items() if all(i in (j,k) for i,j,k in zip(x,X[a],X[b]))]
assert closure('ИЛЭ','СЭЭ')==['ИЛЭ','СЛЭ','СЭЭ','ИЭЭ']
print(len(parts),len(sup),len(quasi))
with zipfile.ZipFile(src(100)) as z:
 assert z.testzip() is None
 def load(s):return z.read('octochotomies-audit/'+s)
 assert load(src(50).name)==src(50).read_bytes()
 I,K,S=[json.loads(load(s+'.json')) for s in ('inputs','catalogue','statistics')]
assert M==I['models'] and K['statistics']==S
counts=collections.Counter()
for row in K['classes']:
 a,b=row['types'];cl=closure(a,b)
 assert sum(1<<I['type_order'].index(t) for t in cl)==row['inclusion_closure']
 single=False
 for bits in range(1,256):
  p=[i for i in range(8) if bits>>i&1];c={X[t][i] for i in p for t in (a,b)}
  if sum(all(x[i] in c for i in p) for x in X.values())==2:single=True;break
 counts[1 if single else 2 if len(cl)==2 else 0]+=1
assert counts=={1:64,2:48,0:8}
assert sum(not x['common'] for x in K['source_formula_audit'])==42
print(counts)
