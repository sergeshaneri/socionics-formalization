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
f=fig[0]
assert [M['ИЛЭ'][a] for a in f['labels']]==[int(f['targets'][j]) for j in f['mapping']]
for n,row in zip([4,2,1],fig[1]['rows']):
 for p in (1,0):
  hits=[]
  for t,m in M.items():
   yes=all((m[a] in {1,4,5,8})==(p if j<2 else 1-p) for j,a in enumerate(['ЧИ','БС','ЧС','БИ'][:n]))
   assert yes==(T[t][3]==p)
   hits.append(yes)
  assert sum(hits)==int(row[2-p])
