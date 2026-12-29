import csv,json,re,itertools,collections
from pathlib import Path
def get(f):return json.loads(Path(f+'.json').read_text('utf-8-sig'))
def save(f,rows):
 with open(f+'.csv','w',encoding='utf-8-sig',newline='') as h:
  w=csv.DictWriter(h,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
d=get('evidence')|get('evidence_ru')
L=get('local')
S=d['sources']
for k,v in L.items():
 S[k]=['Сергей Шанэри (site, file credit unverified)','','sources/primary/'+v['file'],{'T':'https://fractalsocionics.ru/signs/4-svezhak/','O':'https://fractalsocionics.ru/signs/oktohotomii/'}.get(k,'https://github.com/sergeshaneri/socionics-wiki/blob/'+v['blob'])]
assert [L[k]['blob'] for k in 'TO']==['948d74de97a75467a969ce5bca3f7486f25791da','7eb0fbfb8e9cedf13d7efcf1cc976302b851a66a']
ru='ИЛЭ СЭИ ЭСЭ ЛИИ ЭИЭ ЛСИ СЛЭ ИЭИ ЛИЭ ЭСИ СЭЭ ИЛИ ИЭЭ СЛИ ЛСЭ ЭИИ'.split()
en='ILE SEI ESE LII EIE LSI SLE IEI LIE ESI SEE ILI IEE SLI LSE EII'.split()
tr=dict(zip(ru,en))
U=frozenset(en)
def group(a):return frozenset(tr.get(x,x) for x in a)
def part(a,n=4):return frozenset(group(a[i:i+n]) for i in range(0,len(a),n))
def show(g):return ' '.join(sorted(g))
def complete(p):return set.union(set(),*p)==U and sum(map(len,p))==16
P={};C={};F={};terms=[];errors=[]
def issue(source,page,raw,why):errors.append(dict(source=source,page=page,raw=raw,issue=why))
def add(obj,x,k,page,kind='usage',lang='en',level='high'):
 author,date,title,url=S[k]
 terms.append(dict(object=obj,original=x,lang=lang,source=k,author=author,date=date or 'n.d.',title=title,url=url,section=page,origin=kind,match_confidence=level))
def reg(i,p):
 assert complete(p) and p not in P.values(),i
 P[i]=p
 for j,g in enumerate(sorted(p,key=lambda g:min(en.index(x) for x in g)),1):
  assert g not in C
  C[g]=i+'.'+str(j)
for k,n in [('T',4),('O',8)]:
 for j,(line,h) in enumerate(L[k]['heads']):
  i=k+str(j+1).zfill(2)
  rows=L[k]['rows'][n*j:n*j+n]
  reg(i,frozenset(group(r) for _,r,_ in rows))
  add(i,h.split('##')[-1].strip('# '),k,line,'formula' if k=='T' else 'heading','ru')
  for l,g,xs in rows:
   for x in xs:add(C[group(g)],x,k,l,'usage','ru')
for j,r,e in [(1,'Стимульная группа','Stimulus group'),(3,'стили коммуникации','communication styles'),(5,'кольца заказа',''),(6,'стили взаимодействия с обществом','styles of interaction with society'),(7,'соционический темперамент','socionic temperament'),(14,'','Club'),(18,'психосексуальность','Psychosexuality ~ Romance Style')]:
 for x,k,lang in [(r,'T','ru'),(e,'ET','en')]:
  if x:add('T%02d'%j,x,k,'§'+str(j),'usage',lang)
for k in ('ET','EO'):
 for j,(line,h) in enumerate(L[k]['heads']):
  end=L[k]['heads'][j+1][0] if j+1<len(L[k]['heads']) else 999999
  rows=[(l,group(g),xs) for l,g,xs in L[k]['rows'] if line<l<end]
  i=k[1]+str(j+1).zfill(2)
  ok={g for l,g,x in rows}==P[i]
  if not ok:issue(k,line,h,str([show(g) for l,g,x in rows if g not in P[i]])+' missing '+str([show(g) for g in P[i]-{g for l,g,x in rows}]))
  for l,g,xs in rows:
   if g in P[i]:
    for x in xs:add(C[g],x,k,l,'parallel text')
   elif xs:issue(k,l,xs,show(g))
  add(i,re.sub(r'^[\d.# ]+','',h),k,line,'formula' if k=='ET' else 'heading','en','high' if ok else 'provisional')
keys='I2 R2 U1 U3 I4 R4 G2 I3 R3 U4 U2'.split()
first={k:frozenset(x for x,*r in d['wiki'] if r[j]==d['wiki'][0][j+1]) for j,k in enumerate(keys)}
first.update(G4=group([x for x in en if x[-1]=='E']),G3=group([x for x in en if x[0] in 'IS']),I1=group([x for x in en if 'I' in x[:2]]),R1=group([x for x in en if 'L' in x[:2]]))
for j,(k,(a,b,c)) in enumerate(d['key'].items()):
 g=first[k]
 reg(k,frozenset([g,U-g]))
 add(k,c,'K0',k,'index')
 def poles(v,src,loc,lang,kind='usage',level='high'):
  for obj,x in zip([C[g],C[U-g]],v):add(obj,x,src,loc,kind,lang,level)
 for v in (a,b):
  if v=='same':continue
  add(k,v,'K12',k,'key')
  poles(v.split('/')[::-1] if k in ('G2','G3','G4','U1') else v.split('/'),'K12',k,'en','key')
 if k in keys:
  t=keys.index(k)+1
  poles([next(r[t] for r in d['wiki'] if r[0] in h) for h in [g,U-g]],'w0','Overview col '+str(t),'en','table')
 r=d['ru'][j]
 add(k,r,'w2','Классификация / Альтернативные названия','normalized order','ru')
 poles(r.split('-'),'w2','Классификация / Альтернативные названия','ru')
 for v in d['alt'].get(k,[]):
  add(k,v,'w2','Альтернативные названия','reported variant','ru','medium')
  poles(v.split('-'),'w2','Альтернативные названия','ru','reported variant','medium' if k!='U3' else 'provisional')
for src,order in [('R','G4 G3 G2 I4 R4 I1 R1 R2 I2 R3 I3 U1 U4 U2 U3'),('E','G4 I4 I1 U1 U4 R4 R1 R2 R3 U3 U2 I2 I3 G3 G2')]:
 for k,(l,x) in zip(order.split(),L[src]['heads']):
  x=re.sub(r'^[#\d. ]+','',x)
  add(k,x,src,l,'parallel heading','ru' if src=='R' else 'en')
  if '/' in x and '(' not in x:
   for o,v in zip([k+'.1',k+'.2'],x.split('/')):add(o,v,src,l,'parallel text','ru' if src=='R' else 'en')
for i,p in P.items():
 F[i]={k for k,g in first.items() if all(t<=g or t.isdisjoint(g) for t in p)}
 assert len(F[i])==len(p)-1,(i,F[i])
assert len(P)==65 and len(C)==290 and len(set(map(frozenset,F.values())))==65
for s in d['form']:
 f=set(re.findall('[GURI][1-4]',s))
 i=next(i for i in F if F[i]==f)
 for x in s.split('(')[1][:-1].split('/'):add(i,x,'K0',s,'formula name')
for k,xs,g in d['classes']:
 if group(g) not in C or len(group(g))!=len(g):issue(k,xs[0],g,'invalid class');continue
 for x in xs:add(C[group(g)],x,k,show(group(g)),'translated repost' if k=='w3' else 'class label')
for k,h,labels,m in d['roman']:
 p=part(m)
 if p not in P.values():issue(k,h,m,'unknown partition');continue
 i=next(i for i in P if P[i]==p)
 add(i,h,k,h,'usage','ru')
 for z,arr in enumerate(labels):
  for j,x in enumerate(arr):
   kind='placeholder' if x.startswith('[') else 'usage' if not z else {'Темпераменты':'author label','Стили планирования':'via Вера Стратиевская','Психоаналитические группы':'alternative'}.get(h,'symbolic socionics')
   add(C[group(m[4*j:4*j+4])],x,k,h,kind,'ru')



# Mironov: infer each X from co-occurrence in independent tables
def findp(a):
 p=part(a)
 return next((i for i in P if P[i]==p),'')
direct={d['pdfGroup'][int(t)-3]:(t,page,findp(a)) for t,(page,a) in d['pdf'].items()}
votes=collections.defaultdict(collections.Counter)
for n,(_,_,i) in direct.items():
 if i:
  for x in d['mir'][n-1][1]:votes[x].update(F[i])
X={x:v.most_common(1)[0][0] for x,v in votes.items()}

cross=[]
for n,(label,xs) in enumerate(d['mir'],1):
 f={X[x] for x in xs}
 i=next((i for i in F if F[i]==f),'')
 t,page,obs=direct.get(n,('','',''))
 other=findp(d['reprint'].get(str(n),[]))
 cross.append(dict(number=n,name=label,X=' '.join(xs),table=t,page=page,observed=obs,reprint_sample=other,inferred=i))
 


ex=get('extra');S.update(ex['extra'])
assert len(set(X.values()))==15 and all(v.most_common(2)[0][1]>v.most_common(2)[1][1] for v in votes.values())
assert len({r['inferred'] for r in cross})==35
save('X',[dict(symbol=x,key=X[x],support=v[X[x]],votes=str(dict(v))) for x,v in votes.items()])
save('mironov',cross)
for r in cross:
 n=r['number'];i=r['inferred']
 if r['table'] and r['observed']!=i:issue('j1',r['page'],str(r),'composition vs X')
 if r['name']:add(i,r['name'],'j1',f"p.{37 if n<10 else 38} table 1 №{n}",'author label (fn.1)' if n in (9,15) else 'usage','ru','high' if r['observed']==i else 'medium')
for n,x,page,kind in [(3,'группа погашения',37,'note'),(3,'группой «равновесия»',41,'author proposal'),(19,'группа релаксации',38,'note'),(9,'группа резонанса по рациональным функциям',37,'author label'),(15,'группа резонанса по иррациональным функциям',38,'author label'),(6,'мобилизацией',42,'via Шехтер, Кобринская, disputed'),(13,'квадратом',45,'disputed')]:
 add(cross[n-1]['inferred'],x,'j1',f'p.{page} №{n}',kind,'ru','medium' if n==15 or 'disputed' in kind else 'high')
assert findp(sum([r[1] for r in ex['matrix']],[]))=='T07'
add('T07','Матрицы','a1','№28 table 1','author framing','ru')
for x,g in ex['matrix']:add(C[group(g)],x,'a1','table 1','ordinal','ru')
for x,g in ex['other']:
 i=C[group(g)].split('.')[0]
 add(i,x,'SD','Малые группы в соционике '+show(group(g)),'single tetrad','ru','medium')
for j,k in enumerate('G4 G2 U2 U4 I1 R1 I3 R3 U3 G3 R4 I4 I2 R2 U1'.split()):
 x=d['ru'][list(d['key']).index(k)]
 if k in ('G3','U1'):x='-'.join(reversed(x.split('-')))
 add(k,x.replace('-',' — '),'SD','Условные обозначения признаков Рейнина','legend','ru')
mono=dict(zip('NeT SiF FeS TiN FeN TiS SeT NiF TeN FiS SeF NiT NeF SiT TeS FiN'.split(),en))
save('notation',[dict(code=k,TIM=v,ru=ru[en.index(v)]) for k,v in mono.items()])
dyads=[]
for j in range(0,120,8):
 block=ex['pairs'][j:j+8]
 p=part([mono[x] for h,t,g in block for x in g],2)
 assert len(set(h for h,_,_ in block))==1 and complete(p) and len(p)==8
 i=next(i for i in P if P[i]==p)
 h=block[0][0];label=h.split('"')[1]
 add(i,label,'KD',h,'dyad family')
 for _,t,g in block:
  o=C[group([mono[x] for x in g])]
  add(o,t.strip('"'),'KD',h+' '+' '.join(g),'dyad label')
 dyads.append(dict(id=i,section=h,ru=L['O']['heads'][int(i[1:])-1][1],pairs=' | '.join(sorted(show(g) for g in p))))
assert len(set(r['id'] for r in dyads))==15
save('dyads',sorted(dyads,key=lambda r:r['id']))
for x in ['MIND','AURA','SPIRIT','BODY']:
 # A1 codes
 mapped={'MIND':'NeT NiT TeN TiN','SPIRIT':'FiN FeN NiF NeF','BODY':'TiS TeS SiT SeT','AURA':'SeF SiF FeS FiS'}[x]
 add(C[group([mono[c] for c in mapped.split()])],x,'KD','A1 '+mapped,'monad table')
v=get('tables');S.update(v['sources'])
for n,(name,classes) in enumerate(v['soc'],1):
 i=findp(sum([g for _,g in classes],[]))
 triad=get('triads')[n-1]
 def product(code):
  base=dict(zip('ENTP',['G4','I1','R1','G3']))
  return frozenset(x for x in U if sum(x not in first[base[y]] for y in code)%2==0)
 f={next(k for k in first if first[k]==product(c)) for c in triad}
 derived=next(z for z in F if F[z]==f)
 if i!=derived:issue('SA',n,classes,'composition vs '+str(triad)+' '+derived)
 for x in name.split(' / '):add(derived,x,'SA',n,'placeholder' if x=='(Undefined)' else 'secondary formula')
 for x,g in classes:
  if x and group(g) in P[derived]:add(C[group(g)],x,'SA',n,'placeholder' if '?' in x else 'secondary')
for k,labels,g in v['ru']:
 i=findp(g);assert i
 if k!='N4':add(i,{'N0':'Стрессоустойчивость','N1':'Формы мышления','N2':'Речевые группы'}[k],k,'title','usage','ru')
 for j,l in enumerate(labels):
  for z,x in enumerate(l.split('|')):
   add(C[group(g[4*j:4*j+4])],x,k,l.split('|')[0],['usage','via А. В. Букалов [2]','via В. В. Гуленко, В. П. Тыщенко [3]'][z],'ru')
for t in terms:
 if t['source']=='w2' and t['object']=='G3.1':t['original']='иррациональность'
 if t['source']=='w2' and t['object']=='G3.2':t['original']='рациональность'
 if t['source']=='w2' and t['object']=='I2' and t['origin']=='reported variant':t['original']='-'.join(reversed(t['original'].split('-')))
 if t['source']=='w2' and t['object']=='I3':t['original']='стратегия-тактика'
 if t['source']=='w2' and t['object']=='I1':t['original']='интуиция-сенсорика'
 if t['source']=='w2' and t['origin']=='normalized order':t['origin']='usage'
 if t['source']=='w2' and t['original'] in ['центральность-периферийность','резолютивность-дискутивность','восходящие-нисходящие','эволюторы-инволюторы']:t['origin']='via В. Гуленко'
 if t['source'] in ('E','ET','EO','R'):t['url']='../../../'+t['title']
 if t['source']=='K12' and 'iNtutive' in t['original']:t['origin']='key (sic)'
for k in ('E','ET','EO','R'):S[k][-1]='../../../'+S[k][2]
for i in P:
 if i.startswith('T'):
  assert any(t['source']=='K0' and t['object']==i for t in terms)
save('exceptions',errors)
save('sources',[dict(id=k,author=a,date=b or 'n.d.',title=c,url=url) for k,(a,b,c,url) in S.items()])
objs=[]
for i,p in sorted(P.items()):
 for g in [None]+sorted(p,key=lambda g:C[g]):
  o=C[g] if g else i
  typ={2:'pole',4:'tetrad',8:'pair'}[len(p)] if g else {2:'dichotomy',4:'tetrachotomy',8:'octochotomy'}[len(p)]
  row=dict(object=o,kind=typ,formula=' '.join(sorted(F[i])),members=show(g) if g else ' | '.join(sorted(map(show,p))))
  for lang in ['ru','en']:
   row[lang]=' | '.join(dict.fromkeys(r['original'] for r in terms if r['object']==o and r['lang']==lang and r['origin'] not in ('formula','placeholder','ordinal') and r['match_confidence']!='provisional'))
  objs.append(row)
save('objects',objs)
for t in terms:
 row=next(r for r in objs if r['object']==t['object'])
 t.update({k:row[k] for k in ('kind','formula','members')})
save('terms',terms)
save('gaps',[r for r in objs if not r['ru'] or not r['en']])
for kind in sorted(set(r['kind'] for r in objs)):
 a=[r for r in objs if r['kind']==kind]
 print(kind,len(a),*[sum(bool(r[k]) for r in a) for k in ('ru','en')],sum(bool(r['ru'] and r['en']) for r in a))
print(len(terms),len(errors),len(S))

