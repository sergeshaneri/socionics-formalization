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
def parts(n):
 a,b=lines(76)[n-1].split('|')[2:4]
 return [x.strip().split('–') for x in a.split(';')],{frozenset(map(int,x.strip().split('–'))) for x in b.split(';')}
for j,ns in [(5,[421,422,423,424]),(6,[446,447]),(12,[473,474])]:
 for t,m in M.items():
  for p in (0,1):
   assert all({frozenset(m[x] for x in pair) for pair in parts(n)[0]}==parts(ns[k^(1-p)])[1] for k,n in enumerate(ns))==(T[t][j]==p)
assert fig[0]['mapping']==[1,0,3,2]
f=fig[1]
for a,k in zip(f['labels'],f['mapping']): assert {M['СЭИ'][x] for x in a.split('–')}==set(map(int,f['targets'][k]))
