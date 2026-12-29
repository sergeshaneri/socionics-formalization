import csv,collections,hashlib
from pathlib import Path
def read(n):
 return list(csv.DictReader(open('input/'+n+'.tsv'),delimiter='\t'))
rows=read('registry')+read('published_core')
F=[r for r in rows if r['layer']=='F' and r['code'] in ('P','E','B')]
extra=[r for r in rows if r['layer']!='F']
heads=list(dict.fromkeys(r['head'] for r in F+extra))
mapping={}
for line in open('map.txt'):
 k,t,d,b,nums=line.strip().split('|')
 for n in nums.split():
  a,*z=map(int,n.split('-'))
  for i in range(a,(z or [a])[0]+1):
   assert i not in mapping,i
   mapping[i]=(k,t,d,b)
def write(name,items):
 with open(name+'.csv','w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=items[0]);w.writeheader();w.writerows(items)
def apa(k):return 'https://pubmed.ncbi.nlm.nih.gov/32079491/' if k=='jamais vu' else 'https://dictionary.apa.org/'+k if k!='—' else ''
direct=set(map(int,'0 25 33 38 47 53 55 66 68 98 100 105 117 118 132 134 162 171 185 192 194 195 197 213 215 230 261 267 275 291 306 314 332 360 368 383 402 409 411 438 470 472 605 607 614'.split()))
for l in open('details.txt'):
 i,k,t,d,b=l.strip().split('|');mapping[int(i)]=(k,t,d,b);direct.add(int(i))
direct-=set([105,110,141,174,181,209,280,299,410,414])
notes={
'F.БИ.230':'Сон, произвольный образ или восприятие наяву? Не кодировать автоматически как галлюцинацию.',
'F.БЭ.37':'Речь об обязанности, переживании долга или устойчивой готовности отвечать за последствия?',
'F.БЭ.148':'Это правило отношений или действие по обозначению допустимого?',
'F.БЭ.150':'Что меняется и по какому признаку различаются процесс и результат восстановления?',
'F.БЛ.58':'Дефиниция как текст или действие выделения существенных признаков? Статья definition в APA относится к оптике.',
'F.ЧЛ.18':'Оптимизация работы или защитное объяснение поступка? Контекст принципов ЧЛ не обосновывает защиту.',
'F.ЧЭ.91':'Средняя самооценка участников, коллективное явление или восприятие наблюдателя?',
'F.БИ.222':'Указан мир или поток. Нет указания на намерения конкретного партнёра.',
'F.ЧЭ.174':'Достаточно ли считывания эмоций без принятия перспективы и разделения переживания?',
'F.БЭ.88':'Нужно ли разделение чувства или достаточно понять точку зрения другого?',
'F.БЛ.25':'Проверка логического хода или торможение импульса? Не указан объект контроля.',
'F.ЧС.189':'Отделить контроль внешнего объекта от удержания собственного ответа.',
'F.ЧС.12':'Уточнить субъекта власти. Контроль другого не означает самоконтроль.',
'F.БС.77':'Для ясночувствования не задан орган или сигнал. Можно ли заменить описанием переживания?',
'F.БИ.274':'Как отличить субъективную уверенность от утверждения о способе получения сведений?',
'F.БС.373':'Назвать внутренний сигнал и акт перенаправления внимания на него.',
'F.БИ.434':'Воспоминание как образ прошлого может быть результатом, а не актом извлечения.',
'F.ЧИ.139':'Уже есть +БЛ. Какая характеристика содержания сохраняется при одинаковом соединении частей?',
'F.БИ.344':'Во что погружён субъект? Внутренний характер не определяет процесс.',
'F.ЧЭ.193':'Развести участие в общем деле и субъективную поглощённость.',
'F.БС.13':'Уточнить ощущение телесной готовности после отдыха.',
'F.ЧЭ.47':'Уточнить активацию или выразительность в конкретной ситуации.',
'F.ЧЭ.15':'Что выделено в эпизоде ужаса, переживание или экспрессия?',
'F.БИ.251':'Чем внутренний ужас отличается от переживания той же эмоции в ЧЭ?',
'F.БЛ.93':'Соединяются суждения, элементы структуры или идеи? Допускается ли общая операция с ЧИ?'}
cross={r['id']:r for r in read('crosswalk')}
output=[]
for r in F+extra:
 id=r['id'];i=heads.index(r['head']);k,t,d,b=mapping[i]
 if i==52:k,t,d,b='representation','процесс','Замещение одного объекта другим в представлении','Уточнить способ наделения знаком, отделить готовый символ'
 if i in (114,115,317):t='процесс'
 if i==114 or i==115:b='Как переводится внимание с одного телесного сигнала на другой?'
 if id=='F.ЧЛ.18':k,t,d='—','не определено','Специальное соответствие не установлено'
 status='нет опоры' if not apa(k) else 'термин' if i in direct and id not in ('F.ЧЭ.91','F.БИ.222','F.ЧЭ.174','G.ЧЭ.3') else 'сопоставление'
 output.append(dict(id=id,слой=r['layer'],аспект=r['aspect'],запись=r['raw'],код_W0026=r.get('code',''),раздел=r['section'],тип_чтения=t,опора=status,термин=k,определение_опоры=d,граница=notes.get(id,b),ссылка=apa(k),источник=r['url'],head=r['head'],индекс=i,F_head=cross.get(id,{}).get('F_head','')))
write('R0024',output)
write('boundaries',[x for x in output if x['код_W0026']=='B' and x['слой']=='F'])
write('definitions',[dict(индекс=i,head=h,термин=k,тип=t,определение=d,граница=b,ссылка=apa(k)) for i,h in enumerate(heads) for k,t,d,b in [mapping[i]]])
for group in [output[:len(F)],output[len(F):],*[ [x for x in output[:len(F)] if x['код_W0026'] in g] for g in ['PE','B']]]:
 print(len(group),collections.Counter(x['опора'] for x in group),len(set(x['термин'] for x in group)-{'—'}))
props=[]
for line in open('proposals.txt'):
 p=dict(zip('аспект исходные_ID предложение уровень содержание критерий граница вопрос авторы PMID'.split(),line.strip().split('|'),strict=True))
 p['ссылка']='https://pubmed.ncbi.nlm.nih.gov/'+p['PMID']+'/'
 props.append(p)
write('proposals',props)
write('unresolved',[x for x in output if x['опора']=='нет опоры'])
refs=[]
def ref(kind,name,url,scope):
 refs.append(dict(тип=kind,источник=name,ссылка=url,доступ=scope))
for line in open('reference_dates.tsv'):
 k,date=line.split()
 ref('словарь','APA Dictionary of Psychology — '+k,apa(k),'Статья, дата обновления MM/DD/YYYY '+date)
for p in props:ref('исследование',p['авторы']+' • '+p['предложение'],p['ссылка'],'Аннотация PubMed' if p['PMID']=='12924865' else 'Аннотация https://europepmc.org/article/MED/'+p['PMID'])
ref('исследование','Moulin et al. 2021',apa('jamais vu'),'Аннотация PubMed')
ref('обзор','Ashby & Maddox 2005','https://pubmed.ncbi.nlm.nih.gov/15709932/','Аннотация https://europepmc.org/article/MED/15709932')
ref('теория','А. Н. Леонтьев. Activity and Consciousness','https://www.marxists.org/archive/leontev/works/1977/leon1977.htm','Фрагмент об условиях и целях')
for a in ['A0235','A0255']:ref('карточка',a,'https://shaneri.ru/socionics-formalization/catalog/reader/'+a+'.html','Сверка результатов и статуса')
for a in ['W0026','R0007']:ref('отчёт',a,'https://github.com/sergeshaneri/socionics-formalization/blob/aa3b1e5139e3f093b29f3a2403103d4df0868f0d/agent-researches/future-research/'+a+'/'+a+'.md','MD')
for a in read('sources'):ref('исходная страница',a['title'],a['url'],'Сверен перечень A' if 'aspekty-i-psihicheskie' in a['url'] else 'Из W0026, без повторного сбора')
write('references',refs)
