import csv,itertools as it
from collections import Counter
from pathlib import Path
KEYS='EBALG'
D=dict(zip('IPFEL SRT'.replace(' ',''),'Ne Te Se Fe Ti Si Fi Ni'.split()))
def read(name):
 with open(name+'.csv',encoding='utf8') as f:return list(csv.DictReader(f))
def write(name,header,rows):
 with open(name+'.csv','w',encoding='utf8') as f:
  w=csv.writer(f);w.writerow(header);w.writerows(rows)
def pm(n):return '+' if n==1 else '-'
def build():
 school=read('school');model=read('model')
 ds={u['type']:u for u in school}
 assert len(ds)==len(school)==len(model)==len({u['type'] for u in model})==16
 X=[];rows=[]
 for u in model:
  t=u['type'];m=u['model'].split();p=int(u['P']);q=int(u['Pr'])
  assert sorted(m)==sorted(D.values()) and abs(p)==abs(q)==1
  h=ds[t];en=[a.split(':') for a in h['EN'].split()]
  assert [a for a,b in en]==h['RU'].split() and all(D[a[1]]==b for a,b in en)
  assert sorted(b for a,b in en)==sorted(m)
  order=[m.index(b)+1 for a,b in en]
  H={b:a[0] for a,b in en};s=''
  for j,a in enumerate(m):
   r=1 if j<4 else -1;c=(-1)**j;d=1 if a in ('Ne','Se','Ti','Fi') else -1
   assert d==p*q*r
   b=1 if (m[j^1][0]+a[0]) in ('FS','ST','TN','NF') else -1
   e=q if a[1]==m[0][1] else -q
   z=''.join(map(pm,[e,b,p*d,q*d,p]))
   assert z==''.join(pm(q*v) for v in [r*c,c,r,p*q*r,p*q])
   X.append((t,j+1,a,p*q,r,c,*z,H[a]))
   s+=z
  rows.append([h['ru'],*[''.join(s[i::5]) for i in range(5)],''.join(H[a] for a in m),''.join(map(str,order))])
 return X,rows
def panels(X,k,inv):
 for panel in it.combinations(sorted(set(x[3:6] for x in X)),k):
  obs=[next(x[6:11] for x in X if x[3:6]==a) for a in panel]
  sig=[''.join(v) for v in zip(*obs)]
  if inv:sig=[''.join('+' if a==v[0] else '-' for a in v) for v in sig]
  if len(set(sig))==5:yield [' '.join(''.join(map(pm,a)) for a in panel),*sig]
def main():
 X,rows=build()
 write('cells',['type','f','aspect','T','R','C',*KEYS,'H'],X)
 write('rows',['ТИМ',*KEYS,'H','order'],rows)
 pairs=[]
 for i,j in it.combinations(range(6),2):
  diff=[x for x in X if x[6+i]!=x[6+j]]
  ops=[u for u in range(8) if all((x[6+i]!=x[6+j])==((x[3] if u&4 else 1)*(x[4] if u&2 else 1)*(x[5] if u&1 else 1)<0) for x in X)]
  assert len(ops)==1
  pairs.append([('EBALGH')[i]+('EBALGH')[j],''.join(a for a,k in zip('TRC',[4,2,1]) if ops[0]&k) or '1',len(diff),*[sum(x[1]==f for x in diff) for f in range(1,9)]])
 write('diff',['pair','factor','total',*range(1,9)],pairs)
 for k in (3,4):
  write('panels'+str(k),['TRC',*KEYS],panels(X,k,k==4))
if __name__=='__main__':main()
def audit(X):
 index={(x[0],x[2]):x for x in X}
 for row in read('examples'):
  for y in ['90','19']:
   for sign,name in [('+','plus'),('-','minus')]:
    for t in row[name+y].split():
     x=index[t,D[row['aspect']]]
     yield ['G1990' if y=='90' else 'V2019',*x[:3],sign,*[int(z!=sign) for z in x[6:]]]
 for t,a,sign in [('LSE','Fi','-'),('LSE','Se','+'),('EII','Fe','-')]:
  x=index[t,a];yield ['E2007',*x[:3],sign,*[int(z!=sign) for z in x[6:]]]
if __name__=='__main__':
 write('audit',['source','type','f','aspect','sign',*KEYS,'H'],audit(build()[0]))
