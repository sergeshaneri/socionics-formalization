from pathlib import Path
import json, re,hashlib
root=Path('../../../sources/primary')
data={}
for k,f in zip(('T','O','ET','EO','R','E'),('4-svezhak','oktohotomii','socion tetrachotomies _4 сlean','octa-chotomies-8','formuly-dihotomij-arp','dichotomies-formulas')):
 b=(root/(f+'.md')).read_bytes()
 s=b.decode('utf8')
 sha=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
 print(k,sha)
 rows=[]
 for i,x in enumerate(s.splitlines(),1):
  x=x.replace(chr(8211),chr(8212)).strip(' #*').replace('*','').replace('\\','')
  if re.match(r'^—[- ]*[А-ЯA-Z]{3} ',x):
   m=x.split('—')
   rows.append([i,m[1].strip('- ').split(),[v.strip() for v in m[2:] if v.strip(' -')]])
 heads=[[i,x.replace('*','').replace('\\','').strip()] for i,x in enumerate(s.splitlines(),1) if re.match({'T':r'^## ','O':r'^\d+\. #','ET':r'^\d+\. #','EO':r'^\d+\. #','R':r'^### ','E':r'^# '}[k],x)]
 if k=='EO':heads.extend([[i,x.replace(chr(92),'')] for i,x in enumerate(s.splitlines(),1) if x.startswith(('# 14','# 15','# 16'))])
 print(len(rows),len(heads),[x for x in rows if len(x[1])!=(4 if 'T' in k else 2)][:3])
 data[k]=dict(file=f+'.md',blob=sha,heads=heads,rows=rows if k not in ('R','E') else [])
Path('local.json').write_text(json.dumps(data,ensure_ascii=False,indent=1),encoding='utf8')
