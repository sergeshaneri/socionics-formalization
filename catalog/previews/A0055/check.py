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
four={5,6,11,12}
for j in range(2,17):
 count=sum(all((m[a] in y)==T[t][j] for t,m in M.items()) for a in M['ИЛЭ'] for y in itertools.combinations(range(1,9),4))
 assert count==fig[0]['values'][2 if j in four else 0 if j in {2,15,16} else 1]
 if j in four:
  for p in (0,1):
   for a in M['ИЛЭ']: assert {m[a] for t,m in M.items() if T[t][j]==p}==set(range(1,9))
f=fig[1]
assert f['rows']==[t for t in T if T[t][5]]
assert f['cells']==[[str(int(M[t]['ЧИ']==int(j))) for j in f['cols']] for t in f['rows']]
