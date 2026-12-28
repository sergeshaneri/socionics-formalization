from pathlib import Path
from zipfile import ZipFile
import json,csv,ast,hashlib,itertools
from collections import Counter
here=Path(__file__).resolve().parent
root=here.parents[2]/'agent-researches'
def data(n):return json.loads(z.read(n+'.json'))
def csvrows(n):return [x for x in csv.reader(z.read(n+'.csv').decode('utf-8-sig').splitlines()) if x][1:]
z=ZipFile(root/'translations.zip');assert z.testzip() is None
g=data('group');P=g['positions'];G=g['product'];T=g['types'];X=range(16);F=range(8)
for x,y in itertools.product(X,repeat=2):assert P[G[x][y]]==[P[x][v-1] for v in P[y]]
names=list(g['relations'].values());H=csvrows('subgroups');S=csvrows('structures')
subs=[{0,*a} for a in itertools.combinations(range(1,16),7) if all(G[x][y] in (0,*a) for x in a for y in a)]
assert len(subs)==len(H)==7
for label,h,four,ab,orb,stab in H:
 B={names.index(n) for n in h.split(', ')};assert B in subs
 assert {tuple(sorted({P[x][j] for x in B})) for j in F}==set(ast.literal_eval(orb))
 assert {names[x] for x in B if G[x][x]}==set(filter(None,four.split(', ')))
 assert [sum(P[x][j]==j+1 for x in B) for j in F]==[len(s.split(', ')) for s in stab.split(' / ')]
 if not four:print(label,orb,sorted(B))
def planes(c):return frozenset(''.join(str(i+1) for i in F if (c[i]&m).bit_count()%2==0) for m in range(1,8))
assert len(S)==30 and {planes((0,*c)) for c in itertools.permutations(range(1,8))}=={frozenset(s[1].split()) for s in S}
for code,h,n,ops,sh in S:
 c=ast.literal_eval(code);assert planes(c)==set(h.split());a=[];b=[]
 for x,p in enumerate(P):
  v=[c[p[c.index(i)]-1] for i in F]
  if all(v[i^j]==v[i]^v[j]^v[0] for i in F for j in F):a.append(names[x])
  if all(v[i]==i^v[0] for i in F):b.append(names[x])
 assert (len(a),a,b)==(int(n),ops.split(', '),sh.split(', '))
 if len(a)==16:print(h,b)
print(Counter(s[2] for s in S))
