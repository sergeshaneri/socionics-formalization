from pathlib import Path
import csv,json,zipfile
root=Path(__file__).resolve().parents[3]/'agent-researches'
stem='torus_minaiev_reinin_'
def rows(f,n):return list(csv.DictReader(f.read(n+'.csv').decode().splitlines()))
w=zipfile.ZipFile(root/(stem+'reproducibility.zip'))
b='torus_socionics_analysis/'
assert w.testzip() is None and len(w.namelist())==26
assert w.read(b+stem+'analysis.md').decode().splitlines()==(root/(stem+'analysis.md')).read_text(encoding='utf8').splitlines()
D={}; H={}
for row in rows(w,b+'data/model_a_torus_coordinates_and_traits'):
 f,x,y,t,v,n,s,i,l,e=map(int,row.values()); H[x,y]=f
 assert n==t*v==s*i==l*e
 D[x,y]=dict(zip('1TBN SIVE'.replace(' ',''),[1,t,v,n,s,i,l,e]))
assert H=={(0,0):3,(2,0):7,(1,1):4,(3,1):8,(0,2):5,(2,2):1,(1,3):6,(3,3):2}
j=json.loads(w.read(b+'data/ito_permutations.json')); ops={}
for row in rows(w,b+'data/ito_affine_torus_representation'):
 name,A,u,v=row.values(); u,v=int(u),int(v)
 perm={f:H[((x+2*y if A=='R' else x)+u)%4,((-y if A=='R' else y)+v)%4] for (x,y),f in H.items()}
 assert [perm[k] for k in j['column_order']]==j['permutations'][name]
 ops[name]=perm
assert len({tuple(p.values()) for p in ops.values()})==len(ops)==16
for name,cycles in [('Передача контроля',['3412','7856']),('Прием заказа',['3618','7254']),('Родственные',['42','86','1','3','5','7']),('Дуальность',['15','26','37','48'])]:
 assert {int(i):int(j) for c in cycles for i,j in zip(c,c[1:]+c[:1])}==ops[name],name
z=zipfile.ZipFile(root/(stem+'extended_reproducibility.zip')); a=stem+'extended/'
assert len(z.namelist())==53 and z.testzip() is None
assert all(z.read(a+'previous/'+n)==w.read(n) for n in w.namelist())
assert z.read(a+stem+'extended_analysis.md').decode().splitlines()==(root/(stem+'extended_analysis.md')).read_text(encoding='utf8').splitlines()
d=a+'new_diagrams/data/'
K={}
for row in rows(z,d+'aspect_torus_coordinates'):
 label,x,y,other=row.values();x,y=int(x),int(y); q=(x+2)%4,(y+2)%4
 assert q==tuple(map(int,other.split(',')));K[x,y]=K[q]=label
assert len(K)==16
faces={};edges={}
for row in rows(z,d+'club_quadra_edge_atlas'):
 c,g,r,s,*_=row.values();edges[c,g]={r,s}
 for key in [c,g]:faces.setdefault(key,set()).update([r,s])
assert len(edges)==16 and all(faces[c]&faces[g]==e for (c,g),e in edges.items())
F=[]
for y in range(2):
 for x in range(4):
  tile={K[i%4,j] for i in (x,x+1) for j in (y,y+1)}
  F.append(next(k for k in faces if faces[k]==tile))
assert len(set(F))==8
print(F)
assert {frozenset(e) for e in edges.values()}=={frozenset([K[x,y],K[(x+i)%4,(y+j)%4]]) for x,y in K for i,j in [(1,0),(0,1)]}
assert {(p,q) for p,q in K if all((p*x+q*y)%4==0 for x,y in H)}=={(0,0),(2,2)}
M={}
for p,q in K:
 for t in '1TBNSIVE':
  val=sum(D[x,y][t]*(-1j)**((p*x+q*y)%4) for x,y in H)/8
  if val:M[t,K[p,q]]=val
assert len(M)==12 and M=={(r['real_trait'],r['toric_character_label']):complex(float(r['real_part']),float(r['imag_part'])) for r in rows(z,d+'fourier_cross_gram')}
