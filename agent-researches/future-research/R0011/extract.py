from pathlib import Path as P
import hashlib,re,json
root=P('../../..')
base='formalization/base/01-hadamard-and-correspondence.md'
a=(root/base).read_text(encoding='utf8')
types={m[1]:m[2].replace(', ','') for m in re.finditer(r'\| (...) \| [^|\n]+ \| [01]{16} \| ([1-8, ]+) \|',a)}
data=dict(A=types,Y=dict(x.split() for x in '''ЛСЭ PSTR
СЛИ SPEI
СЛЭ FLRT
ЛСИ LFIE
ЛИЭ PTSR
ИЛИ TPEF
ИЛЭ ILRS
ЛИИ LIFE
ЭСЭ ESTL
СЭИ SEPI
СЭЭ FRLT
ЭСИ RFIP
ЭИЭ ETSL
ИЭИ TEPF
ИЭЭ IRLS
ЭИИ RIFP'''.splitlines()),files={})
for f in ['4-svezhak.md','oktohotomii.md']:
 b=(root/'sources/primary'/f).read_bytes().replace(b'\r\n',b'\n')
 h=hashlib.sha1(b'blob '+str(len(b)).encode()+bytes(1)+b).hexdigest()
 assert h in (root/'sources/primary/FORMULA-SOURCES.md').read_text(encoding='utf8')
 pairs={}
 for i,l in enumerate(b.decode().splitlines(),1):
  m=re.search(r'→ \(([^)]+)\)',l)
  if m:
   rhs=m[1].replace('**','').replace(chr(92),'')
   if len(pairs)<150 and (f.startswith('4') or i<55 or 'полутакты' in rhs):
    pairs.setdefault(rhs,i)
 data['files'][f]=dict(blob=h,lines=pairs)
P('inputs.json').write_text(json.dumps(data,ensure_ascii=False,indent=1),encoding='utf8')
print(types)

