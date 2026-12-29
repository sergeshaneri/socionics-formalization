"""python extract.py model.html function-signs-formal-analysis.zip (optional)."""
import re,sys,ast,zipfile,html,csv
from pathlib import Path
s=html.unescape(re.sub('<[^>]+>','',Path(sys.argv[1]).read_text()))
en=re.findall(r'^\s*([+-][A-Z]) \(([A-Z][ie])\)\s*$',s,re.M)
ru=re.findall(r'^\s*([+-][ILSETFRP])\s*$',s,re.M)
types=re.findall(r'\(([A-Z]{3}), [A-Z]{4}\)',s)
names=re.findall(r'\(([А-Я]{3})\)',s)
assert len(en)==len(ru)==128 and len(types)==len(names)==16,(len(en),len(ru),types,names)
with open('school.csv','w') as f:
 w=csv.writer(f); w.writerow(['type','ru','EN','RU'])
 for i,t in enumerate(types):
  j=i//4*32+i%4*4
  ix=[j+k for k in (0,1,2,3,16,17,18,19)]
  w.writerow([t,names[i],' '.join(en[k][0]+':'+en[k][1] for k in ix),' '.join(ru[k] for k in ix)])
src=zipfile.ZipFile(sys.argv[2]).read('verify_function_signs.py')
data={n.targets[0].id:ast.literal_eval(n.value) for n in ast.parse(src).body if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and n.targets[0].id in ('MODEL','R','COLS')}
with open('model.csv','w') as f:
 w=csv.writer(f); w.writerow(['type','model','Pr','P'])
 for t,m in data['MODEL'].items():w.writerow([t,' '.join(m),*[2*data['R'][t][data['COLS'].index(c)]-1 for c in ('Pr','P')]])
if len(sys.argv)>3:
 se=html.unescape(re.sub('<[^>]+>','',Path(sys.argv[3]).read_text()))
 assert en==re.findall(r'^\s*([+-][A-Z]) \(([A-Z][ie])\)\s*$',se,re.M)
 assert types==re.findall(r'\(([A-Z]{3}), [A-Z]{4}\)',se)
 with open(sys.argv[4],encoding='utf-8-sig') as f:
  old={r['type']:r for r in csv.DictReader(f)}
 with open('school.csv') as f:
  for row in csv.DictReader(f):
   assert old[row['type']]['G_signed']==row['RU']
