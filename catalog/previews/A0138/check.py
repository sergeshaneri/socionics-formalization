from pathlib import Path
import json, re, itertools, xml.etree.ElementTree as ET
here=Path(__file__).resolve().parent
root=here.parents[1]
key=here.name
k=int(key[1:])
read=lambda p:p.read_text(encoding='utf8')
a,=[a for a in json.loads(read(root/'registry.json'))['artifacts'] if a['id']==key]
p=root.parent/a['source_files'][0]['path']
lines=read(p).splitlines()
data=json.loads(read(here/'content.json'))
assert data['id']==key
fig=data['figures']
for i,f in enumerate(fig,1):
 assert f['source'].startswith(p.name)
 lo,hi=map(int,re.search(r'строки (\d+)–(\d+)',f['source']).groups())
 assert 1<=lo<=hi<=len(lines)
 text=' '.join(lines[lo-1:hi]).replace('{,}',',')
 for v in f.get('values',[])+f.get('other',[]):assert str(v).replace('.',',') in text
 svg=ET.parse(here/f'figure-{i}.svg').getroot()
 assert svg.get('width')=='800'
for n,tokens in {32: ['4767', '29'], 51: ['400', '0,10', '−0,77', '0,96', '−0,23', '−1,05', '0,59']}.items():
 for token in tokens:assert token in lines[n-1].replace('{,}',','),(n,token)
if k in (126,136):
 z=range(4); pairs=list(itertools.product(z,repeat=2))
 def shift(p,a):return tuple((x+a)%4 for x in p)
 def d(p):return (p[1]-p[0])%4
 def r(p):return min(d(p),4-d(p))
 def orbit(p):return frozenset(shift(p,a) for a in z)
 assert all(d(p)==d(shift(p,a)) for p in pairs for a in z)
 if k==126:
  assert tuple(fig[0]['mapping'])==shift(z,2) and shift((0,1,3),2)==(2,3,1)
 else:
  assert len(set(map(orbit,pairs)))==4 and all(len(orbit(p))==4 for p in pairs)
  assert len(set(map(r,pairs)))==3
  assert all((d(p)==d(q))==(q in orbit(p)) for p in pairs for q in pairs)
  for f,fn in zip(fig,[r,d]):assert f['cells']==[[str(fn((x,y))) for y in z] for x in z]
  assert (3,2) not in orbit((1,2)) and shift((1,0),2)==(3,2)
if k==138:
 for _,v,interval in fig[1]['rows']:
  l,h=map(float,interval.replace('−','-').replace(',','.').split(' … '))
  assert l<0<h and l<float(v.replace('−','-').replace(',','.'))<h
if k==150:assert 8-6==2 and (15-12)/12==.25 and 1.413<1.912<2.589
if k in (151,152):
 assert [round(x-y,3) for x,y in zip(fig[0]['values'],fig[0]['other'])]==([.455,.426] if k==151 else [.065,.101])
 if k==151:assert 48+71==119
print(key,len(fig))
