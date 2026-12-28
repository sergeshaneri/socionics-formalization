"""Machine-translate public RU preview text offline with Argos RU→EN 1.9.
Only source/target prose strings are translated. Math spans and type codes are
protected; the build preserves original reports and numerical diagrams.
"""
from __future__ import annotations
import argparse, collections, json, pathlib, re, sys, time, xml.etree.ElementTree as ET
ROOT = pathlib.Path(__file__).resolve().parents[1]
NS = '{http://www.w3.org/2000/svg}'
CYR = re.compile(r'[А-Яа-яЁё]')
TYPE_MAP = dict(zip('ИЛЭ СЭИ ЭСЭ ЛИИ ЭИЭ ЛСИ СЛЭ ИЭИ ЛИЭ ЭСИ СЭЭ ИЛИ ИЭЭ СЛИ ЛСЭ ЭИИ'.split(), 'ILE SEI ESE LII EIE LSI SLE IEI LIE ESI SEE ILI IEE SLI LSE EII'.split()))
ASPECT_MAP = dict(zip('ЧИ БИ ЧС БС ЧЛ БЛ ЧЭ БЭ'.split(), 'Ne Ni Se Si Te Ti Fe Fi'.split()))
CODE_MAP = {**TYPE_MAP, **ASPECT_MAP, 'АРП':'ARP', 'ИТО':'ITR', 'ТИМ':'TIM', 'ТИМы':'TIMs', 'ТИМов':'TIMs', 'ТИМам':'TIMs', 'ТИМах':'TIMs', 'ТИМа':'TIM', 'ТИМу':'TIM'}
CODE_RX = re.compile(r'(?<![А-Яа-яЁё])('+'|'.join(sorted(CODE_MAP,key=len,reverse=True))+r')(?![А-Яа-яЁё])')
GLOSSARY = [
 (r'\bаспектон(?:а|у|ом|е)?\b', 'Aspecton'),(r'\bфункцион(?:а|у|ом|е)?\b','Functionon'),
 (r'\bсоцион(?:а|у|ом|е)?\b','socion'),(r'\bвафельн[а-яё]+\b','waffle'),
 (r'\bнальност[а-яё]*\b','nality'),(r'\bтальност[а-яё]*\b','tality'),(r'\bвертност[а-яё]*\b','vertness'),
 (r'\bоктохотоми[а-яё]*\b','octochotomy'),(r'\bоктахотоми[а-яё]*\b','octochotomy'),
 (r'\bтенсер[а-яё]*\b','Tencer'),(r'\bминаев[а-яё]*\b','Minaev'),(r'\bрейнин[а-яё]*\b','Reinin'),
 (r'\bчурюмов[а-яё]*\b','Churyumov'),(r'\bгуленко\b','Gulenko'),(r'\bкас[ью]юк[а-яё]*\b','Kasyukov'),
 (r'\bтетрад(?:ы|ам|ами|ах|у|е|а)?\b','tetrad'),
]
# Protect original filenames and all sequences of math symbols, numbers, Latin/Greek identifiers.
# All protected chunks must survive verbatim, even when the neural decoder normalizes Unicode.
FILE = r'(?:«[^»\n]+\.(?:md|pdf|csv|json|zip|txt|py|html)»|[\w.\-()]+\.(?:md|pdf|csv|json|zip|txt|py|html))'
ATOM = r'[A-Za-z0-9Α-Ωα-ωϕϑϵϱϰµ₀-₉₊-ₜ⁰-ⁿ¹²³ᴀ-ᶿℤℝℚℂℕℓ∞∅∈∉∋∩∪⊂⊃⊆⊇⊕⊙⊗⊥∥∘→←↔⇒⇔≠≤≥≈≅≡∑∏√∣∧∨¬∀∃∂Δ×÷±−–—⟨⟩⟪⟫+*=^|/\\{}\[\]()`_%#%§°·.,:!?-]+'
MATH_RX = re.compile(r'\$[^$\n]+\$|\\\([^\n]+?\\\)|'+FILE+r'|'+ATOM+r'(?:[ \u00a0]+'+ATOM+r')*')
PLACE = re.compile(r'\[\s*ZZ\s*(\d+)\s*ZZ\s*\]', re.I)
BREAK = re.compile(r'(?<=[.!?])\s+(?=[А-ЯЁA-Z«„])')
POST = [(r'\bModel [АA]\b', 'Model A'),(r'\bmodel [АA]\b','Model A'),(r'\bsocialion(?:s)?\b','socion'),(r'\bsociology\b','socionics'),(r'\bReynin\b','Reinin'),(r'\bReinyn\b','Reinin'),(r'\btetrachotomies\b','tetrachotomies'),(r'\bnucleus\b','kernel'),(r'\bnuclei\b','kernels'),(r'\bprototypes\b','preimages'),(r'\bprototype\b','preimage'),(r'\bprecise action\b','faithful action'),(r'\bprecision conditions\b','faithfulness conditions'),(r'\baccuracy conditions\b','faithfulness conditions'),(r'\bcaptures every point\b','fixes every point'),(r'\border subgroup (\d+)\b',r'subgroup of order \1')]

def normalize(s):
 s=CODE_RX.sub(lambda m: CODE_MAP[m.group()],s)
 s=re.sub(r'\bмодел(?:ь|и|ью|ю|е)\s+[АA]\b','Model A',s,flags=re.I)
 s=re.sub(r'\bмодел(?:ь|и|ью|ю|е)\s+[ГG]\b','Model G',s,flags=re.I)
 # Preserve uncommon terminology without losing inflection in the translation of common words.
 for rx,v in GLOSSARY[:-1]:s=re.sub(rx,v,s,flags=re.I)
 return s

def protected(s):
 spans=[]
 def save(m):
  x=m.group()
  # punctuation by itself or alone at sentence edges does not require protection
  if not re.search(r'[A-Za-z0-9Α-Ωα-ω₀-₉⁰-ⁿ¹²³ᴀ-ᶿℤℝℚℂℕ∞∅∩∪⊕⊙⊗⊥∘→←↔⇒⇔≠≤≥≈≅≡∑∏√∈∉∂×÷±−–—⟨⟩⟪⟫*=^§\\]',x) and len(x)<3:return x
  tail=""
  while len(x)>1 and x[-1] in ".,;:!?":tail=x[-1]+tail;x=x[:-1]
  spans.append(x); return f'[ZZ{len(spans)-1}ZZ]'+tail
 return MATH_RX.sub(save,normalize(s)),spans

def valid_result(r,spans):
 ix=[int(x) for x in PLACE.findall(r)]
 # New unprotected integers are not permitted (the neural engine sometimes invents or changes them).
 return collections.Counter(ix)==collections.Counter(range(len(spans))) and not re.search(r'\bZZ\d',PLACE.sub('',r),re.I)

def restore(r,spans):
 s=PLACE.sub(lambda m:spans[int(m.group(1))],r)
 for rx,v in POST:s=re.sub(rx,v,s,flags=re.I if 'Model' not in v else 0)
 s=re.sub(r'([.,;:!?])\1+',r'\1',s)
 return s

def read_fields(root=ROOT):
 reg=json.loads((root/'catalog/registry.json').read_text('utf8'))
 vals=set()
 def add(x):
  if isinstance(x,str) and x.strip() and CYR.search(x):vals.add(x)
 for t in reg['topics']: add(t['label']); add(t.get('description'))
 for a in reg['artifacts']:
  add(a.get('title')); add(a.get('summary'))
  for g in a.get('reported_results',[]):add(g.get('text'));add(g.get('basis'))
  for k in ('limitations','verification_notes'):
   for s in a.get(k,[]):add(s)
 for p in (root/'catalog/previews').glob('*/content.json'):
  data=json.loads(p.read_text('utf8'))
  for k,v in data.items():
   if k!='figures':add(v)
   else:
    for f in v:
     for k in ('title','alt','caption','source'):add(f.get(k))
 for p in (root/'catalog/previews').rglob('*.svg'):
  for el in ET.parse(p).getroot().iter():
   if el.tag in [NS+'text',NS+'tspan',NS+'title',NS+'desc']:add(el.text)
 lab_file=root/'catalog/previews-en/lab-fields.json'
 if lab_file.exists():
  for entries in json.loads(lab_file.read_text('utf8')).values():
   for x in entries:add(x)
 return vals

class Engine:
 def __init__(self,path):
  sys.path.insert(0,str(path/'deps'));import ctranslate2 as ct,sentencepiece as sp
  d=path/'model/translate-ru_en-1_9'; self.t=ct.Translator(str(d/'model'),device='cpu',compute_type='int8',intra_threads=4); self.s=sp.SentencePieceProcessor(model_proto=(d/'sentencepiece.model').read_bytes())
 def batch(self,texts):
  if not texts:return []
  inp=self.s.encode(texts,out_type=str)
  res=self.t.translate_batch(inp,beam_size=2,batch_type='tokens',max_batch_size=1536,max_decoding_length=512,replace_unknowns=True)
  return [self.s.decode(x.hypotheses[0]).strip() for x in res]

def slices(s):
 # One sentence per translation unit avoids model dropping trailing sentences.
 return BREAK.split(s.strip())

def process(engine,strings):
 normalized=[]; jobs=[]
 for s in strings:
  text=normalize(s)
  if not CYR.search(text): normalized.append([text]); continue
  ss=slices(text); normalized.append(ss); jobs.extend(t for t in ss if CYR.search(t))
 unique=list(dict.fromkeys(jobs)); prep=[protected(x) for x in unique]; first=engine.batch([x for x,_ in prep]); tr={}; fallback=[]; retry=[]
 for src,(inp,spans),out in zip(unique,prep,first):
  if valid_result(out,spans) and (out or not src):tr[src]=restore(out,spans)
  else:retry.append((src,inp,spans,out))
 # Different punctuation on the markers often gets a faithful result on the second pass.
 def alt_text(inp):return PLACE.sub(lambda m:f'<x{m.group(1)}>',inp)
 alt_rx=re.compile(r'<\s*x\s*(\d+)\s*>',re.I)
 res=engine.batch([alt_text(x[1]) for x in retry])
 for (src,inp,spans,prev),out in zip(retry,res):
  out=alt_rx.sub(lambda m:f'[ZZ{m.group(1)}ZZ]',out)
  if valid_result(out,spans) and out:tr[src]=restore(out,spans)
  else:fallback.append((src,inp,spans))
 # Guaranteed fallback: translate prose fragments separately and restore every protected math span verbatim. This can reduce fluency; mark MT globally.
 fragment_jobs=[]; fragment_parts=[]
 for src,inp,spans in fallback:
  pieces=re.split(r'(\[ZZ\d+ZZ\])',inp); fragment_parts.append(pieces)
  fragment_jobs.extend(p.strip() for p in pieces if CYR.search(p))
 fu=list(dict.fromkeys(fragment_jobs)); ft=engine.batch(fu); fmap=dict(zip(fu,ft))
 for (src,inp,spans),pieces in zip(fallback,fragment_parts):
  out=[]
  for piece in pieces:
   if CYR.search(piece):
    t=fmap.get(piece.strip(),''); t=t if t else piece.strip()
    out.append((' ' if piece[:1].isspace() else '')+t+(' ' if piece[-1:].isspace() else ''))
   else:out.append(piece)
  tr[src]=restore(''.join(out),spans)
 result=[' '.join(tr.get(x,x) for x in parts) for parts in normalized]
 return result,len(fallback),len(unique)

def main():
 ap=argparse.ArgumentParser(); ap.add_argument('--model',type=pathlib.Path,required=True); ap.add_argument('--out',type=pathlib.Path,default=ROOT/'catalog/previews-en/translations.json');ap.add_argument('--batch-size',type=int,default=100); args=ap.parse_args()
 vals=read_fields(); args.out.parent.mkdir(parents=True,exist_ok=True)
 data=json.loads(args.out.read_text('utf8')) if args.out.exists() else {'model':'Argos Russian → English 1.9, CTranslate2 local CPU','translations':{},'fallback_sentences':0,'sentences':0}; cache=data['translations']; remaining=sorted(vals-cache.keys(),key=lambda x:len(x)); print('unique fields',len(vals),'remaining',len(remaining),flush=True); engine=Engine(args.model); start=time.time()
 for i in range(0,len(remaining),args.batch_size):
  part=remaining[i:i+args.batch_size]; out,fb,n=process(engine,part)
  cache.update(zip(part,out)); data['fallback_sentences']+=fb; data['sentences']+=n
  tmp=args.out.with_suffix('.tmp');tmp.write_text(json.dumps(data,ensure_ascii=False,indent=1)+'\n','utf8');tmp.replace(args.out)
  print(f'{len(cache)}/{len(vals)} fields, {data["fallback_sentences"]}/{data["sentences"]} fallback sentences, elapsed {time.time()-start:.1f}s',flush=True)
if __name__=='__main__': main()
