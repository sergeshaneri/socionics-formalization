import csv,itertools,re
from pathlib import Path
from collections import Counter
def read(n):
 with open('data/'+n+'.csv',encoding='utf-8-sig') as f:return list(csv.DictReader(f))
def write(n,h,rows):
 with open('out/'+n+'.csv','w',encoding='utf8') as f:
  w=csv.writer(f,lineterminator='\n')
  w.writerow(h.split());w.writerows(rows)
def indexed(n):return {tuple(list(r.values())[:2]):r for r in read(n)}
def run():
 Path('out').mkdir(exist_ok=True)
 G=read('geometry');T=[r['TIM'] for r in G];I=range(16)
 D=[int(r['tetrad'],2) for r in G]
 assert sorted(D)==list(I) and len(set(T))==16
 assert all(int(r['delta'],2)^15==int(r['agreement'],2)==D[i] for i,r in enumerate(G))
 R={r['computed']:r for r in read('structure')}
 P=indexed('pairs');Q={(r['A_ru'],r['B_ru']):r for r in read('directions')}
 C={r['pair']:r for r in read('coverage')}
 W={r['']:r for r in read('wiki')}
 M={r['ТИМ']:list(r.values())[1:] for r in read('models')}
 src=Path('data/source_tables.md').read_text()
 assert [re.findall('[А-Я]+',l) for l in src.splitlines() if l.startswith('| ') and 'ТИМ' not in l and len(re.findall('[А-Я]+',l))==9][:16]==[[a,*M[a]] for a in T]
 assert len(P)==len(Q)==256 and len(C)==136
 pairs=[];L={};diff=[];p=read('p')
 for n in ('839','p','fig1','fig2','signs'):
  for i,r in enumerate(read(n)):
   if n in ('839','p'):
    assert r['type']==T[i] and r['label']==p[i]['label']
    mask=r['plus_mask']
   elif n=='signs':
    assert r['ТИМ']==T[i]
    mask=''.join(list(r.values())[1:])
   else:mask=r['dark_mask']
   assert len(mask)==16
   for j,v in enumerate(mask):
    s=str(1-bin(i&j).count('1')%2)
    if s!=v:diff.append([n,i,T[i],j,v,s])
 write('masks','source P TIM feature observed Walsh',diff)
 print('mask differences',Counter(x[0] for x in diff))
 for i,j in itertools.product(I,repeat=2):
  a,b=T[i],T[j];u=P[a,b];v=Q[a,b]
  perm=''.join(str(1+M[b].index(x)) for x in M[a])
  c=L[i,j]=R[perm]['code']
  assert perm==u['permutation']==v['A_to_B'] and c==v['relation']
  assert R[perm]['reverse']==Q[b,a]['relation']
  w=W[u['A_en']][u['B_en']]
  assert w==u['WS']==next(r['wiki'] for r in G if r['code_ref']==c)
  k=i^j
  assert D[i]^D[j]==int(G[k]['delta'],2)
  raw=G[k]['code_ref']
  pred=G[k^10 if not D[i]&4 and k&4 else k]["code_ref"]
  assert pred==c
  key=next(t for t in (v['pair'],Q[b,a]['pair']) if t in C)
  pairs.append([i,j,a,b,perm,c,u['id'],w,key,k,raw,pred])
 write('pairs','i j A B permutation relation A0246_id Wiki A0251_pair xor naive oriented',pairs)
 print('pairs',len(pairs),'naive misses',sum(x[-2]!=x[-1] for x in pairs))
 write('matrix','A '+' '.join(T),[[T[i],*[L[i,j] for j in I]] for i in I])
 edges=[]
 for r in read('strokes'):
  f=r['figure'];z=list(map(int,r['vertices_P'].split()))
  for i,j in zip(z,z[1:]+z[:1]):
   edges.append([f,r['style'],T[i],T[j],L[i,j]])
 write('edges','fig style A B code',edges)
 print('edges',Counter((x[0],x[-1]) for x in edges))
 sym=[]
 for m in (1,-1):
  for k in range(4):
   def g(i):return (m*i+4*k+(0 if m==1 else 3))%16
   t=Counter((L[i,j],L[g(i),g(j)]) for i,j in L)
   for (a,b),n in sorted(t.items()):sym.append([m,k,a,b,n])
   print(m,k,sum(n for (a,b),n in t.items() if a==b),len(t))
 write('symmetry','m k before after count',sym)
 rows=[]
 for line in src.splitlines()[-16:]:
  vals=re.findall('[1-8]',line)
  perm=''.join(vals['15628437'.index(x)] for x in '12345678')
  rows.append([line.split('|')[1].strip(' *'),perm,R.get(perm,{}).get('code','?')])
 write('A0220','label sorted_permutation code',rows)
if __name__=='__main__':run()
