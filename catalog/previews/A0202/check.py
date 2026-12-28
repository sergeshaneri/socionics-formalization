from pathlib import Path
import json, csv, zipfile, itertools
here=Path(__file__).resolve().parent
root=here.parents[2]
fig=json.loads((here/'content.json').read_text(encoding='utf8'))['figures']
reg=json.loads((root/'catalog/registry.json').read_text(encoding='utf8'))['artifacts']
def path(i): return root/next(x for x in reg if x['id']==f'A{i:04}')['source_files'][0]['path']
def lines(i): return path(i).read_text(encoding='utf8').splitlines()
z=zipfile.ZipFile(path(56))
def read(n): return z.read('audit_reinin_package/'+n).decode('utf-8-sig')
def rows(n): return list(csv.reader(read('data/'+n+'.csv').splitlines()))[1:]
primary=(root/'sources/primary/markdown таблицы.md').read_text(encoding='utf8')
table=[[s.strip() for s in l.replace(chr(92),'').replace('*','').strip().strip('|').split('|')] for l in primary.splitlines() if l.startswith('|')]
for r in rows('model_a')+rows('reinin'): assert r in table,r
M={t:{a:j for j,a in enumerate(m,1)} for t,*m in rows('model_a')}
T={t:[None]+list(map(int,r)) for t,*r in rows('reinin')}
assert len(M)==len(T)==16 and M.keys()==T.keys()
assert lines(31)[157:163]==lines(202)[133:139]
assert lines(31)!=lines(202)
for v in T.values(): assert (v[4]==v[8])==v[5]
for ab,row in zip(fig[0]['rows'],fig[0]['cells']):
 a,b=map(int,ab)
 assert sum((v[4],v[8])==(a,b) for v in T.values())==4
 assert row==[str(a*b),str(int(a==b))]
assert T['СЭИ'][4]==T['СЭИ'][8]==0
