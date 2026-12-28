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
assert z.testzip() is None and z.read('audit_reinin_package/'+path(55).name)==path(55).read_bytes()
A=json.loads(read('results/source_formula_audit.json'))
assert len(A)==1872
for j,n in enumerate(sorted(set(r['source'] for r in A))):
 s=[r for r in A if r['source']==n]
 assert sum(not r['valid_structure'] for r in s)==fig[0]['values'][j]
 assert sum(bool(r['failed_claimed']) and r['valid_structure'] for r in s)==fig[0]['other'][j]
for j,(a,b,y) in enumerate([('БС','БИ',{1,3}),('ЧИ','ЧС',{5,7}),('БЛ','БЭ',{6,8}),('ЧЭ','ЧЛ',{2,4})]):
 r,=[r for r in A if r['source']=='03-4-svezhak.md' and r['line']==414+j]
 ok={t for t,m in M.items() if {m[a],m[b]}==y}
 assert ok==set(r['passing'])==set('СЭИ ИЭИ ИЛИ СЛИ'.split())
 assert [str(int(t in ok)) for t in fig[1]['rows']]==[row[j] for row in fig[1]['cells']]
