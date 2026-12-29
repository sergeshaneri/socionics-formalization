from functools import lru_cache
import ast,csv,re,json,hashlib
from pathlib import Path
assert __debug__
d=json.load(open('evidence.json'))
src=json.load(open('sources.json'))
def line(i,j):return d[str(i)][str(j)]
def nums(x):return re.findall('[1-8]',x)
def ru(x):return re.findall('[А-Я]{2,3}',x)
def en(x):return x.translate(str.maketrans('ИЛЭС','ILES'))
a,b=[ast.literal_eval(t.value) for t in ast.parse(d['model']).body]
aspects=ru(line(6,259))[1:]
names=dict(zip('Ne Si Fe Ti Te Fi Se Ni'.split(),aspects))
M={}; P={}; R={}; tables=[]
def write(f,rows):
 with open(f+'.csv','w',newline='') as h:csv.writer(h).writerows(rows)
for k in range(16):
 t,*v=ru(line(12,12+k+k//4))
 assert [t]+v==ru(d['f5'][1+k+k//4])
 m={x:str(j+1) for j,x in enumerate(v)}
 assert m==dict(zip(aspects,nums(line(6,261+k)))) and t==ru(line(6,261+k))[0]
 bits=list(map(int,re.findall('[01]',line(12,34+k))))
 assert ru(line(12,34+k))[0]==t
 e,u,l,n=[bits[i] for i in [1,3,7,14]]
 assert m=={x:str(next(i for i,s in b.items() if s==(av==e,an==n,f==(u if an else l)))) for x,(av,an,f) in a.items()}
 t=en(t);M[t]=m;P[t]=bits[4]
 g=dict(zip(nums(line(6,284)),nums(line(6,286+k))))
 assert g=={M['ILE'][x]:m[x] for x in m}
 R[t]=g
 tables.append([t,bits[4],''.join(m[x] for x in aspects),286+k,line(6,286+k).split('|')[1].strip(' *'),''.join(g[x] for x in '12345678')])
write('models',[['TIM','dem','psi_Chi_Bs_Che_Bl_Chl_Be_Chs_Bi','RU_line','relation','g_12345678']]+tables)
assert R['EIE']['1']=='8' and R['EIE']['6']=='1'
def pairs(v):return [tuple(sorted(v[i:i+2])) for i in range(0,len(v),2)]
def parse(x):
 l,r=x.replace('*','').split('→')
 l=l.split('|')[0];r=r.split('|')[0]
 v=[names.get(y,y) for y in re.findall('[NSTF][ei]|[ЧБ][ИЛСЭ]|[1-8]',l)]
 return (sorted(pairs(v)) if '~' in l and not nums(l) else v),nums(r),'~' if '~' in l else '>' if '>' in l else '='
def valid(x,m):
 v,w,op=parse(x)
 if not w:return True
 a=[m[z] for z in (sum(v,()) if v and type(v[0])==tuple else v)]
 if op=='=':return set(a)<=set(w)
 assert len(a)==len(w)==8,(x,a,w)
 p,q=pairs(a),pairs(w)
 return sorted(p)==sorted(q) if op=='~' else any(p==q[i:]+q[:i] for i in range(4))
def hits(x,m=M):return {t for t,y in m.items() if valid(x,y)}
def fix(x):return re.sub(r'4( ?)6(?=[* \\]*\| long vertical)',r'4\g<1>7',x)
@lru_cache(None)
def block(i,j):
 a=d[str(i)]
 h=max(int(k) for k,x in a.items() if int(k)<j and '→' not in x)
 r=min([int(k) for k,x in a.items() if int(k)>j and '→' not in x]+[9999])
 group=re.findall('[A-Z]{3}',en(line(i,h)))
 xx=[(k,fix(x)) for k,x in a.items() if h<int(k)<r and nums(x.split('→')[-1])]
 res=set(M)
 for k,x in xx:
  res &=hits(x)
  if not set(group)<=hits(x):print('mismatch',i,k,x,group,hits(x))
 assert res==set(group),(i,h,group,res)
 return group,h,len(xx),res
for j,y in zip([630,702,791,797,804],[528,594,673,679,686]):
 assert parse(fix(line(5,j).replace('БИ БС','БЛ БС').replace('длинные вертикальные','long vertical')))==parse(line('primary',y))
for j,x in d['2'].items():
 assert hits(fix(x),R)=={t for t in M if P[t]==(int(j)<135)}
for i,j in [(0,1),(2,2),(3,3),(4,4)]:
 assert [parse(x) for x in d[str(i)].values() if 'long vertical' in x and '16253846' in ''.join(nums(x))]==[parse(x) for x in d['f'+str(j)].values()]
assert hashlib.sha256(Path('positions.csv').read_bytes()).hexdigest()=='44a2eabd99832852695d89b9508c022b3190ce0fae838caf891b5557d20a2209'
rows=[];blocks=[];seen=set()
for p,j,s,z in list(csv.reader(open('positions.csv',encoding='utf-8-sig')))[1:]:
 i=next(i for i in range(5) if '/'+p+'/' in src['s'+str(i)][0])
 j=int(j);x=line(i,j);y=fix(x);si=int(s=='right')
 assert ''.join(nums(x.split('→')[si]))==z=='16253846'
 assert ''.join(nums(y.split('→')[si]))=='16253847'
 m=R if i==2 else M
 pole=hits(y,m)
 assert len(pole)==8 and hits(x,m)==({'ILE'} if i==2 and j==131 else set()),(i,j,hits(x,m))
 alt=y.split('→');alt[si]=re.sub('1( ?)6',r'1\g<1>7',x.split('→')[si])
 assert not hits('→'.join(alt),m)
 dem=P[next(iter(pole))]
 assert pole=={t for t in M if P[t]==dem}
 group='Д' if dem else 'А'
 r=[797 if dem else 803,462 if dem else 469,284,None,None][i]
 if i!=2:
  assert parse(y)==parse(line(13,125 if dem else 132))==parse(line('primary',679 if dem else 685))
 if i>=3:
  g,h,c,res=block(i,j)
  r,= [int(k) for k,u in d[str(i+5)].items() if 'длинные вертикальные' in u and set(block(i+5,int(k))[0])==set(g)]
  gr,hr,cr,rr=block(i+5,r)
  assert set(g)<=pole
  blocks.append([p,h,j,c,' '.join(g),' '.join(sorted(res)),hr,r,cr,' '.join(sorted(rr))])
  group+=' · '+' '.join(g)
 if i in (1,3,4):assert parse(y)==parse(line(i+5,r))
 seen.add((p,j))
 rows.append([p,j,s,z,'16253847',group,r,x,y,' '.join(sorted(pole))])
assert len(seen)==48 and len(rows)==49 and len(blocks)==41
write('results',[['page','line','side','original','proposed','group','ru_line_or_table','source_line','proposed_whole_line','pole']]+rows)
write('blocks',[['page','heading','line','conditions','group','EN_result','RU_heading','RU_line','RU_conditions','RU_result']]+blocks)
print('OK 49 / 48 / 41')
for i in range(5):
 for x in d['control'+str(i)].values():assert fix(x)==x
assert '191' in d['control4'] and '41' in d['control3']
assert hits(line(2,131),R)=={'ILE'}
assert hits(fix(line(2,131)).replace('4 7','4 6',1),R)==set()
assert hits(fix(line(2,131)).replace('1 6','1 7'),R)!={t for t in M if P[t]}
assert len({(p,j,s) for p,j,s,*_ in rows})==49
assert sum(r[3] for r in blocks)==sum(r[8] for r in blocks)==330
assert set(tuple(g[M[u][x]] for x in aspects) for u in M for g in R.values())==set(tuple(m[x] for x in aspects) for m in M.values())
for u in M:
 for v in M:
  rel={M[u][x]:M[v][x] for x in aspects}
  assert rel in R.values()
  assert valid(fix(line(2,131)),rel)==(P[u]==P[v])
  for j in (138,139):assert valid(fix(line(2,j)),rel)==(P[u]!=P[v])
print('OK 16 TIM, 16 ITR, 256 ordered pairs, 330 + 330 numeric conditions, controls and negative tests')
