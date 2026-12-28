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
