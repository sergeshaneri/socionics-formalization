import csv,itertools,hashlib
from pathlib import Path
from collections import Counter
def rows(f):return list(csv.DictReader(open(f+'.csv',encoding='utf-8-sig')))
r=rows('delta'); s={x['id'] for x in rows('sources')}
assert len(r)==len({(x['id'],x['lang']) for x in r})==218
assert Counter((x['kind'],x['lang']) for x in r)=={('tetrachotomy','RU'):13,('tetrad','RU'):67,('tetrad','EN'):18,('pair','RU'):120}
U='ILE SEI ESE LII EIE LSI SLE IEI SEE ILI LIE ESI IEE SLI LSE EII'.split()
assert {x['TIMs'] for x in r if x['kind']=='pair'}=={' '.join(t) for t in itertools.combinations(sorted(U),2)}
axes=dict(zip('G2 G3 G4 I1 I2 I3 I4 R1 R2 R3 R4 U1 U2 U3 U4'.split(),'EP P E N ENP NP EN T ETP TP ET NT ENTP NTP ENT'.split()))
def sign(t,a):
 v=dict(zip('ENTP',[t[-1]=='E','I' in t[:2],'L' in t,t[0] in 'IS']))
 return sum(v[i] for i in axes[a])%2
for x in r:
 assert set(x['sources'].split())<=s
 assert bool(x['form'])==(x['status'] not in ['open','unnamed'])
 if x['kind']=='pair':continue
 sets=x['TIMs'].split(' | ')
 if x['kind']=='tetrachotomy':assert sorted(' '.join(sets).split())==sorted(U)
 for g in sets:
  assert len(set(g.split())&set(U))==4
  for a in x['formula'].split():assert len({sign(t,a) for t in g.split()})==1
print('PASS',len(s),'sources',len(r),'unique rows',Counter(x['status'] for x in r))
if Path('SHA256SUMS').exists():
 for line in open('SHA256SUMS'):
  h,f=line.strip().split('  ')
  assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==h
 print('SHA256 OK')
