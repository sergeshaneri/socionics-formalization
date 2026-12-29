import csv, json, ast, hashlib, sys, tempfile, subprocess, shutil
from pathlib import Path
from itertools import combinations
from collections import Counter
if not __debug__: raise RuntimeError('Run without -O')
def read(file):
 with Path(file).open(encoding='utf-8-sig',newline='') as f:
  a=list(csv.DictReader(f))
 if Path(file).name=='X.csv':
  for r in a:r['votes']=ast.literal_eval(r['votes'])
 return a
def block(s):return frozenset(s.split())
def split(s):return frozenset(map(block,s.split(' | ')))
objects=read('objects.csv')
O={r['object']:r for r in objects}
assert len(O)==len(objects)==355
U=frozenset(r['TIM'] for r in read('notation.csv'))
assert len(U)==16
P={k:split(r['members']) for k,r in O.items() if '.' not in k}
assert len(set(P.values()))==len(P)==65
D={k:p for k,p in P.items() if len(p)==2}
assert Counter(map(len,P.values()))=={2:15,4:35,8:15}
for k,p in P.items():
 assert frozenset.union(*p)==U and all(len(g)*len(p)==16 for g in p)
 assert p=={block(O[k+'.'+str(j+1)]['members']) for j in range(len(p))}
 keys=O[k]['formula'].split()
 assert len(keys)==len(p)-1
 # Intersect the named poles for each TIM
 assert {frozenset.intersection(*(next(g for g in D[x] if t in g) for x in keys)) for t in U}==p
assert {g for p in P.values() if len(p)==8 for g in p}==set(map(frozenset,combinations(U,2)))
assert {r['id']:split(r['pairs']) for r in read('dyads.csv')}=={k:p for k,p in P.items() if len(p)==8}
T=read('terms.csv')
S={r['id']:r for r in read('sources.csv')}
assert len(T)==1032 and len(S)==43
for r in T:
 assert r['original'].strip() and r['section'] and r['lang'] in ('ru','en')
 assert all(r[x]==O[r['object']][x] for x in ('formula','members','kind'))
 assert all(r[x]==S[r['source']][x] for x in ('author','title','url','date'))
assert read('gaps.csv')==[r for r in objects if not (r['ru'] and r['en'])]
assert len(read('exceptions.csv'))==18
M=read('mironov.csv')
assert len(set(r['inferred'] for r in M))==35 and sum(r['observed']==r['inferred'] for r in M)==29
print('PASS 355 objects, 65 distinct partitions reconstructed, 120 unique pairs, 1032 records, 43 source IDs, 201 gaps, 18 issues')
with tempfile.TemporaryDirectory(dir='.') as tmp:
 for f in Path('.').glob('*.json'):shutil.copy(f,tmp)
 subprocess.run([sys.executable,str(Path('build.py').resolve())],cwd=tmp,check=True,stdout=subprocess.PIPE)
 for f in sorted(Path(tmp).glob('*.csv')):
  assert read(f)==read(f.name),f.name
 print('PASS offline rebuild',len(list(Path(tmp).glob('*.csv'))),'CSV tables, mapping order ignored in X.votes')
if Path('SHA256SUMS.txt').exists():
 for line in Path('SHA256SUMS.txt').read_text().splitlines():
  h,n=line.split('  ',1)
  assert hashlib.sha256(Path(n).read_bytes()).hexdigest()==h,n
 print('PASS SHA-256')

