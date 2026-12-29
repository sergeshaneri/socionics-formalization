"""Optional extraction from archived originals (see sources.csv). Python, bs4 and Poppler."""
import csv,sys,re,subprocess
from pathlib import Path
from bs4 import BeautifulSoup
root=Path(sys.argv[1])
def save(n,rows):
 with open('data/'+n+'.csv','w',encoding='utf8') as f:csv.writer(f,lineterminator='\n').writerows(rows)
for f,k,name in [('wiki',0,'wiki'),('markdown-tablicy',0,'models'),('markdown-tablicy',1,'signs')]:
 t=BeautifulSoup((root/f).read_text(),'html.parser').select('table')[k]
 save(name,[[a.get_text(strip=True) for a in r.select('th,td')] for r in t.select('tr') if r.get_text(strip=True)])
def pop(cmd):return subprocess.check_output(cmd,stderr=subprocess.DEVNULL)
for f,pg in [('p',4),('839',3)]:
 s=pop(['pdftotext','-layout','-f',str(pg),'-l',str(pg),str(root/(f+'.pdf')),'-']).decode()
 rows=re.findall(r'\(([А-Я]{3})\)\s+([+–\s]{30,})\s+([А-Я]{2})',s)
 assert len(rows)==16
 save(f,[['type','plus_mask','label']]+[[a,''.join('1' if x=='+' else '0' for x in b.split()),c] for a,b,c in rows])
for page in [2,3]:
 pix=pop(['pdftoppm','-gray','-scale-to','1250','-singlefile','-f',str(page),'-l',str(page),str(root/'p.pdf')])
 magic,size,m,pix=pix.split(b'\n',3)
 assert size==b'884 1250'
 def mean(x,y):
  return round(sum(pix[(round(y)+j)*884+round(x)+i] for i in range(-7,8) for j in range(-7,8))/225)
 rows=[]
 for a in range(16):
  r,c=divmod(a,4)
  if page==2:
   x,y=161+179.3*c,346+206.5*r
   d=[-38.5,-13,13,38.5]
   pts=[(x+i,y-64) for i in d]+[(x+64,y+i) for i in d]+[(x-i,y+64) for i in d]+[(x-64,y-i) for i in d]
  else:
   pts=[(143+168.7*c+37.5*j,209+224.2*r+41.5*i) for i in range(4) for j in range(4)]
  vals=[mean(*p) for p in pts]
  rows.append([a,''.join('1' if v<232 else '0' for v in vals),*vals])
 save('fig'+str(page-1),[['P','dark_mask',*range(16)]]+rows)
