from pathlib import Path as P
import csv,json,hashlib,zipfile
def read(f):return P(f).read_text(encoding='utf-8-sig')
def write(f,s):P(f).write_bytes(s.encode())
def table(f,rows):
 with open(f,'w',encoding='utf-8-sig',newline='') as h:
  w=csv.DictWriter(h,fieldnames=rows[0]); w.writeheader();w.writerows(rows)
src={r['id']:r for r in csv.DictReader(read('sources.psv').splitlines(),delimiter='|')}
data=json.loads(read('inputs.json'))
keys='ISELPRFT'
asp='ЧИ БС ЧЭ БЛ ЧЛ БЭ ЧС БИ'.split()
codes='Ne Si Fe Ti Te Fi Se Ni'.split()
g=[s.split() for s in read('G.txt').splitlines()]
cross=[]
def typ(t):return t.translate(str.maketrans('ILSE','ИЛСЭ'))
for t,*seq in g:
 r=typ(t);a=data['A'][r]; y=data['Y'][r]
 assert sorted(a)==list('12345678') and sorted(x[1] for x in seq)==sorted(keys)
 A=''.join(keys[a.index(i)] for i in '12345678')
 G=''.join(str(A.index(s[1])+1) for s in seq)
 Y=''.join(str(A.index(s)+1) for s in y)
 cross.append(dict(type=t,ru=r,A=A,G_signed=' '.join(seq),Yu=y,G_to_A=G,Yu_to_A=Y))
print(set((c['G_to_A'],c['Yu_to_A']) for c in cross))
assert len(set(c['type'] for c in cross))==16
assert all(c['G_to_A']=='18362547' and c['Yu_to_A']=='1245' for c in cross)
table('models.csv',cross)
rows=[]
def add(s,o,x,key,loc='',conf='high',basis='source'):
 rows.append(dict(term=x,object=o,mapping=key,detail=loc,confidence=conf,basis=basis,**src[s]))
def group(s,o,names,ids,loc='',conf='high',basis='source'):
 names=names.split('|')
 assert len(names)==len(ids),(names,ids)
 for x,k in zip(names,ids):
  for z in x.split('/'):add(s,o,z,k,loc,conf,basis)
A=['A'+i for i in '12345678']
blocks=['A12','A34','A56','A78']
h='3/1 4/1 1/1 2/1 1/2 2/2 3/2 4/2'.split()
ch='15628437'
for s,n in dict(C='программная|творческая|ролевая|болевая|суггестивная|активационная|ограничительная|фоновая',L='Программа|Творчество|Ролевая|Болевая|Внушение/суггестия|Активация|Контроль|Эталон',T='Program|Creative|Role|Vulnerable|Suggestive|Activation|Control|Standard',K='Базовая/программная|Творческая|Ролевая|Болевая/ТНС|Внушаемая/суггестивная|Активационная/референтная|Ограничительная/рамочная|Фоновая/демонстративная',H='Leading/base|Creative|Role|Vulnerable/point of least resistance/PoLR|Suggestive|Mobilizing|Ignoring|Demonstrative').items():
 for i,x in enumerate(n.split('|')):
  group(s,'A.function',x,[A[i]],h[i] if s=='H' else str(ch.index(str(i+1))+1 if s=='C' else i+1),'medium' if s=='H' else 'high','block alignment' if s=='H' else 'source')
group('L','A.block','ЭГО|СУПЕРЭГО|СУПЕРИД|ИД',blocks)
group('L','A.block.gloss','ПОНИМАНИЕ|ПРОТИВОДЕЙСТВИЕ|ПОМОЩЬ|УПРАВЛЕНИЕ',blocks)
group('T','A.block','EGO|SUPER-EGO|SUPER-ID|ID',blocks,'Freudian vocabulary adapted')
group('H','A.block','Ego|Superego|Superid|Id',blocks,'','medium','block alignment')
group('H','A.ring','Mental|Vital',['A1234','A5678'],'','medium','block alignment')
group('B','A.ring','Ментальное кольцо|Витальное кольцо',['A1234','A5678'],'рис. 2','medium','B + H')
for i,k in enumerate(h):
 add('H','half-phase',k,A[i],k,'medium','H + L')
 add('D','ring-first',k[::-1],A[i],['ЭГО','СУПЕРЭГО','СУПЕРИД','ИД'][i//2],'medium','within-block order inferred')
for i,p in enumerate(['35','46','17','28']):
 add('B','phase','I II III IV'.split()[i]+' такт','A'+p,'рис. 2','medium','B + H')
group('R','IM','полутакты|телотактов|полетактам|статотактов|динамотактов',['IM.half','IM.body','IM.field','IM.static','IM.dynamic'],'I такт и вводный текст')
group('E','IM','body phase|field phase|half-phases|phases of IM',['IM.body','IM.field','IM.half','IM.phase'])
group('U','IM','телотакта|полетакта',['IM.body','IM.field'],'217')
for i,x in enumerate('сенсорика интуиция логика этика'.split()):
 add('U','IM.phase',x,'SNLE'[i],'217')
 for p in ['интротимная ','экстратимная ']:
  j=('FIPE' if p.startswith('интро') else 'STLR')[i]
  add('U','IM.half',p+x,asp[keys.index(j)],'217–218','medium','OCR normalized, ditto marks expanded, colour key')
group('F','Yu.channel','Программный|продуктивным/творческим|КНС/канал наименьшего сопротивления|суггестивным',['Yu'+n for n in '1234'],'I–IV')
group('F','psych.general','логика|этика|сенсорика|интуиция',['L','E','S','N'],'таблица перед описанием восьми функций')
group('F','psych.attitude','Деловая логика|Структурная логика|Этика эмоций|Этика отношений|Волевая сенсорика|Сенсорика ощущений|Интуиция возможностей|Интуиция времени',['ЧЛ','БЛ','ЧЭ','БЭ','ЧС','БС','ЧИ','БИ'],'Символ / Название / Действие функции','high','symbol concordance')
for i,x in enumerate('Thinking Feeling Sensation Intuition'.split()):
 add('J','psych.general',x,'J.'+x,'X, both attitudes §'+'1368'[i])
 for a in ['Extraverted','Introverted']:
  add('J','psych.attitude',x,'J.'+a+'.'+x,'X, '+a+' §'+'1368'[i])
group('J','psych.rank','Principal|Auxiliary',['J.principal','J.auxiliary'],'§11')
for i,x in enumerate(asp):
 add('C','aspect',x,'I.'+x,'k='+str(i+1))
 add('M','G.symbol',keys[i]+' ('+codes[i]+')','I.'+x,'quadra 1','medium','unsigned alignment F/C/M')
group('G','G.function','Управляющая|Творческая|Ролевая|Пусковая|Демонстративная|Манипулятивная|Тормозная|Контролирующая',['G'+str(i+1) for i in range(8)])
group('V','G.function','дуальная|контролирующей',['G6','G8'])
gb=['G12','G34','G56','G78']
group('G','G.block','Блок социальной миссии|Блок социальной адаптации|Блок творческой самореализации|Блок инфляции',gb)
group('M','G.block','social mission|social adaptation|creative self-realization|Problematic (inflation)',gb)
group('G','G.energy','Энергомаксимум|Энергооптимум|Энергоминимум|Энергопессимум',['G15','G26','G37','G48'])
group('G','G.property','ведущая|ведомая|устойчивая|неустойчивая|экстернальная|интернальная',['G1258','G3467','G1368','G2457','G1234','G5678'],'§§1.1–1.4','high','collected predicates')
group('K','A.class','Диагональные блоки|Квазидиагональные блоки|Инертно-контактные блоки|Мерности|Блоки границ|Горизонтальные блоки|Вертикальные блоки',['unresolved']*7,'','low','membership not transcribed')
for s,f in zip('SO',data['files'].values()):
 for rhs,line in f['lines'].items():
  q=rhs.split(' | '); loc='L'+str(line)
  if len(q)==3:add(s,'A.dimension' if q[0].startswith('мерность') else 'A.block',q[0],'A'+q[1].replace(' ',''),loc)
  if len(q)==2:
   k=q[0].replace(' ','')
   if '~' in k or '>' in k:add(s,'A.partition',q[1],'A'+k,loc)
   elif len(k)==4:add(s,'A.property',q[1],'A'+k,loc)
group('C','A.property','ситуационные',['A2367'],'§1.4 c3','medium','C c3 + S')
group('W','A.function','Leading|Creative|Role|Vulnerable/PoLR|Suggestive/DS|Mobilising/HA|Ignoring|Demonstrative',A,'Semantics')
group('W','IM.element','Extroverted Intuition|Introverted Sensation|Extroverted Ethics|Introverted Logic|Extroverted Logic|Introverted Ethics|Extroverted Sensation|Introverted Intuition',['I.'+x for x in asp],'Semantics','high','symbol alignment W/C')
group('P','A.dimension','One-Dimensionality|Two-Dimensionality|Three-Dimensionality|Four-Dimensionality',['A45','A36','A27','A18'],'1D–4D','medium','by dimension in S')
group('P','A.property','Public|Private|Strong|Weak',['A1234','A5678','A1278','A3456'],'opening dichotomies','medium','interpretation by role and S')
for i,z in enumerate('Этика эмоций|Сенсорика ощущений|Логика процессов|Интуиция времени|Логика структурная|Интуиция возможности|Этика отношений|Сенсорика волевая'.split('|')):
 add('T','symbol.alt',z,'I.'+asp[keys.index('ESPTLIRF'[i])],'Example of the Model A, ESE '+str(i+1),'medium','image alt text')
 rows[-1]['lang']='ru'
group('P','A.property','Bold|Cautious|Valued|Subdued|Demanding|Supplying',['A1368','A2457','A1256','A3478','A1357','A2468'],'Bold and Cautious, four blocks','medium','block membership and complements')
table('terms.csv',rows)
assert next(r for r in cross if r['type']=='ILE')['A']=='ILFRSETP'
assert next(r for r in cross if r['type']=='ESE')['A']=='ESPTLIRF'
assert set(src)==set(r['id'] for r in rows)
assert len(set(h))==8 and len(set(ch))==8
for s in 'CLTKHW':
 assert set(r['mapping'] for r in rows if r['id']==s and r['object']=='A.function')==set(A)
for s in 'SO':
 parts=[r['mapping'][1:] for r in rows if r['id']==s and r['object']=='A.partition']
 assert '17>28>35>46' in parts
 assert all(sorted(p.replace('~','').replace('>',''))==list('12345678') for p in parts)
poles={r['mapping'][1:] for r in rows if r['id']=='S' and r['object']=='A.property'}
assert len(poles)==14 and all(''.join(sorted(set('12345678')-set(x))) in poles for x in poles)
for c in cross:
 assert all(set(c['A'][int(i)-1] for i in q) in [set(j) for j in ('IT','PL','FS','ER')] for q in ['17','28','35','46'])
assert len(rows)==len(list(csv.DictReader(read('terms.csv').splitlines())))
stats=f"{len(rows)} entries, {len(src)} sources, {sum(r['lang']=='ru' for r in rows)} ru, {sum(r['lang']=='en' for r in rows)} en"
print(stats)
write('checks.txt',stats+'\nPASS 16 types, 128 G and 64 Yu matches, ILE and ESE anchors, 6 complete A sets, 14 complementary poles, S/O partitions, 64 homogeneous pairs, CSV readback.\n')
bibliography='\n'.join(f"- **{i}** {r['author']} ({r['date']}). [{r['title']}]({r['url_or_path']}). {r['locator']}. [{r['status']}]" for i,r in src.items())
for lang in ['ru','en']:
 write('report.'+lang+'.md',read(lang+'.txt').replace('{stats}',stats)+'\n'+bibliography+'\n')
files='build.py extract.py G.txt inputs.json sources.psv ru.txt en.txt report.ru.md report.en.md terms.csv models.csv checks.txt'.split()
def sha(f):return hashlib.sha256(P(f).read_bytes()).hexdigest()+'  '+f+'\n'
write('manifest.sha256',''.join(map(sha,files)))
files.append('manifest.sha256')
with zipfile.ZipFile('R0011.zip','w') as z:
 for f in files:z.writestr(zipfile.ZipInfo(f),P(f).read_bytes(),compress_type=zipfile.ZIP_DEFLATED)
with zipfile.ZipFile('R0011.zip') as z:
 assert not z.testzip() and all(z.read(f)==P(f).read_bytes() for f in files)
write('SHA256SUMS.txt',''.join(map(sha,files+['R0011.zip'])))
print(read('SHA256SUMS.txt'))

