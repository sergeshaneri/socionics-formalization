import re,html,json,hashlib,csv,subprocess,concurrent.futures,zipfile,sys
from pathlib import Path
src=json.loads(Path('sources.json').read_text())
cache=Path(sys.argv[1]) if len(sys.argv)>1 else Path('cache')
cache.mkdir(exist_ok=True)
def fetch(k):
 u,h=src[k]
 p=cache/k
 if not p.exists():subprocess.run(['curl','-fsSL','--retry','2',u,'-o',str(p)],check=True)
 if hashlib.sha256(p.read_bytes()).hexdigest()!=h:
  print('changed',k)
  assert k.startswith('s') or k=='a'
with concurrent.futures.ThreadPoolExecutor(6) as pool:list(pool.map(fetch,src))
assert zipfile.ZipFile(cache/'w.zip').read('positions.csv')==Path('positions.csv').read_bytes()
assert '49 подозрительных' in (cache/'a').read_text()
def lines(k):return ['']+(cache/k).read_text().splitlines()
def norm(x):return re.sub(r'[\s*\\]','',x)
def public(i):return norm(html.unescape(re.sub('<[^>]*>','',(cache/f's{i}').read_text())))
d={}
for i in [*range(10),12,13]:
 a=lines('n'+str(i))
 live=public(i)
 if i<5:
  assert a==lines('o'+str(i))
  flags=[(j,s) for j,x in enumerate(a) if '→' in x for s,y in zip(('left','right'),x.split('→')) if '~' in y and re.sub('[^1-8]','',y)=='16253846']
  assert flags==[(int(r['line']),r['side']) for r in csv.DictReader(open('positions.csv',encoding='utf-8-sig')) if '/'+r['page']+'/' in src[f's{i}'][0]]
  assert live.count('16~25~38~46|longvertical')==len(flags)
  d['control'+str(i)]={j:x for j,x in enumerate(a) if 'long vertical' in x and '16253847' in ''.join(re.findall('[1-8]',x)) and '→' in x}
 if i in (3,4,8,9):
  lo,hi={3:(1459,1797),4:(107,2072),8:(1488,1840),9:(99,1414)}[i]
  cuts=[j for j in range(lo,hi+1) if len(a[j])<100 and len(re.findall('[А-ЯA-Z]{3}',a[j]))==(2 if i in (3,8) else 4) and ('—' in a[j] or '–' in a[j])]+[hi+1]
  keep=[]
  for l,r in zip(cuts,cuts[1:]):
   if any('1625384' in re.sub(r'\D','',x) and ('long vertical' in x or 'длинные вертикальные' in x) for x in a[l:r]):
    r=next((k for k in range(l+1,r) if a[k].startswith('# ') or a[k].startswith('## ')),r)
    keep+=[l]+[j for j in range(l,r) if '→' in a[j]]
 else:keep={0:[204,216,228],1:[445,453],2:[128,129,131,132,135,136,138,139],5:[630,702,791,797,803,804],6:[259,*range(261,277),284,*range(286,302),462,469],7:[231,233,238,242],12:[*range(12,31),*range(34,50)],13:[125,132]}[i]
 d[str(i)]={j:a[j] for j in keep}
 cursor=0
 for j in keep:
  x=a[j]
  if (i in (3,4,8,9) and '→' not in x) or ('long vertical' in x or 'длинные вертикальные' in x or i in (5,7)) and x.strip():
   t=norm(x).lstrip('#')
   loc=live.find(t,cursor)
   assert loc>=0,(i,j,t)
   cursor=loc+len(t)
  if i in (6,12) and x.startswith('|'):
   t=norm(x).replace('|','')
   assert t in live,(i,j,t)
for i,j in [(6,9),(7,8),(8,13)]:assert lines(f'f{i}')==lines(f'n{j}')
for i in range(1,5):
 d['f'+str(i)]={j:x for j,x in enumerate(lines('f'+str(i))) if 'long vertical' in x and '16253846' in re.sub(r'\D','',x)}
d['primary']={j:lines('primary')[j] for j in (528,594,673,679,685,686)}
d['f5']=lines('f5')[5:25]
d['model']='\n'.join(lines('model')[12:21])
Path('evidence.json').write_text(json.dumps(d,ensure_ascii=False,indent=1))
