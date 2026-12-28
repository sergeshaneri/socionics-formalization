"""Build the English web reader from the translated public preview strings.
The Russian reader, original Markdown and research ZIPs are never rewritten.
"""
from __future__ import annotations
import collections,json,pathlib,posixpath,re,sys,xml.etree.ElementTree as ET
from html import escape as esc
from urllib.parse import quote,unquote,urlsplit
from preview_build import sources,check_svg
ROOT=pathlib.Path(__file__).resolve().parents[1]
C=ROOT/'catalog'; RU=C/'previews'; EN=C/'previews-en'; OUT=C/'reader-en'; A=C/'reader_assets'
NS='{http://www.w3.org/2000/svg}'; ET.register_namespace('',NS[1:-1]);ET.register_namespace('xlink','http://www.w3.org/1999/xlink')
CYR=re.compile(r'[А-Яа-яЁё]'); FINAL={
 'model-a-subgroups':'Model A, permutations and subgroups','tetrad-classification':'Tetrachotomies and tetrad classification','research-planning':'Research plans and formulations','tencer-minaev':'Tencer–Minaev traits','group-cocycles':'Groups, 2-cocycles and Model A permutations','trait-systems':'Trait systems and waffle partitions','weaving-theory':'Weaving theory','formalization':'Formalization of finite models','source-audits':'Audits of source formulas and data','presentation-planning':'Talks and educational materials','dual-tetrads':'Duality of tetrachotomies','periodical-reviews':'Literature reviews in mathematical socionics','permutation-literature':'Research reviews on permutation groups','fractal-psychology':'Fractal psychology and nonlinear dynamics','jung-literature':'Jungian and post-Jungian studies','semantics-literature':'Semantics and semiotics','ai-psychology-literature':'AI and psychological research','ai-content-literature':'AI in learning and content creation','philosophy-literature':'Philosophy of science and epistemology','other-artifacts':'Materials and supplements with unresolved relationships'}
# A few consistent local edits of academic terminology; no changes to data/claims.
FIX=[(r'\bthe model A\b','Model A'),(r'\bmodel A\b','Model A'),(r'\bModel A positions\b','Model A function indices'),(r'\bpositions of Model A\b','function indices of Model A'),(r'\bintertype relationships\b','intertype relations'),(r'\binter-type relations\b','intertype relations'),(r'\bsocionic types of information metabolism\b','socionic TIMs'),(r'\bReynin\b','Reinin'),(r'\bReinins\b','Reinin'),(r"\bReinin's signs\b",'Reinin traits'),(r'\bReinin signs\b','Reinin traits'),(r"\bReinin's traits\b",'Reinin traits'),(r'\brice\s*\.\s*(?=\d)','Fig. '),(r'\bprototypes\b','preimages'),(r'\bprototype\b','preimage'),(r'\bnuclei\b','kernels'),(r'\bnucleus\b','kernel')]

def tr(s,cache):
 if not isinstance(s,str):return ''
 if CYR.search(s) and s not in cache:raise KeyError('Untranslated field: '+s[:120])
 t=cache.get(s,s)
 for rx,v in FIX:t=re.sub(rx,v,t,flags=re.I)
 t=re.sub(r'\bfunctions Model A\b','Model A functions',t,flags=re.I)
 t=re.sub(r'\bfunctions of models A and G\b','functions of Models A and G',t,flags=re.I)
 t=re.sub(r'\bmodels A\b','Model A assignments',t,flags=re.I)
 t=re.sub(r'\badditional (?:bars|clocks|ticks|beats)\b','complementary phases',t,flags=re.I)
 if re.search(r'такт',s,re.I):t=re.sub(r'\b(?:bar|clock|beat|tick)(s?)\b',r'phase\1',t,flags=re.I)
 if re.search(r'обход',s,re.I):t=re.sub(r'\bbypass\b','traversal',t,flags=re.I)
 if re.search(r'произведен',s,re.I) and not re.search(r'работ',s,re.I):t=re.sub(r'\bwork(s?)\b',r'product\1',t,flags=re.I)
 if re.search(r'признак',s,re.I) and not re.search(r'\bзнак(?:и|ов|а|ом|у)?\b',s,re.I):t=re.sub(r'\b(?:sign|feature)(s?)\b',r'trait\1',t,flags=re.I)
 t=re.sub(r'\b4 Fresh\b','4 Svezhak',t,flags=re.I)
 t=re.sub(r'\bcarelessness pole\b','carefree pole',t,flags=re.I)
 t=re.sub(r'\bannulators\b','annihilators',t,flags=re.I)
 t=re.sub(r'\bsuper ?ego\b','super-ego',t,flags=re.I)
 t=re.sub(r'\bvisualizations are unprepared\b','Illustrations pending',t,flags=re.I)
 t=re.sub(r'\s+([,.;:])',r'\1',t)
 t=re.sub(r'([.,;:!?])\1+',r'\1',t)
 # Preserve numerical ranges and section spans exactly as recorded.
 for match in re.finditer(r'\d+[–—]\d+',s):
  v=match.group();t=t.replace(v.replace('–','-').replace('—','-'),v)
 return t

def md_link(path,key=''):
 u='../markdown.html?file='+quote(path,safe='')+'&lang=en'
 return u+('&back='+quote(key) if key else '')

def file_link(f,key):
 raw=f['href'];path=unquote(urlsplit(raw).path)
 rel=posixpath.normpath(posixpath.join('catalog/reader-en',path))
 if rel=='..' or rel.startswith('../') or not (ROOT/rel).is_file():raise ValueError('Invalid source file: '+rel)
 suffix=pathlib.PurePosixPath(rel).suffix.lower();name=pathlib.PurePosixPath(rel).name
 if suffix=='.md':
  english=bool(re.search(r'(?:[_\-.])en\.md$',name,re.I))
  label=('Read English source: ' if english else 'Read source: ')+name
  return '<a href="'+esc(md_link(rel,key))+'">'+esc(label)+'</a>'
 label=('Download: ' if f['download'] else 'Open file: ')+name
 return f'<a href="{esc(raw)}"'+(' download' if f['download'] else '')+'>'+esc(label)+'</a>'

def original_card_link(key):return md_link('catalog/artifacts/'+key+'/card.md',key)

def historical_card(key):
 path=C/'en/artifacts'/key/'card.md'
 if not path.is_file():return None
 match=re.search(r'^title:\s*(.+)$',path.read_text('utf8'),re.M)
 if not match:return None
 try:return json.loads(match.group(1))
 except json.JSONDecodeError:return match.group(1).strip('"')

def localize_svg(orig,dest,cache):
 root=ET.parse(orig).getroot(); stats=collections.Counter()
 def rec(el,font=18.0):
  try:font=float(el.attrib.get('font-size',font).removesuffix('px') if isinstance(el.attrib.get('font-size',font),str) else el.attrib.get('font-size',font))
  except ValueError:pass
  if el.tag in (NS+'text',NS+'tspan',NS+'title',NS+'desc') and el.text and CYR.search(el.text):
   before=el.text;after=tr(before,cache);el.text=after;stats['translated']+=1
   # Keep the geometry and all numeric labels intact. For longer English labels,
   # scale the inherited font moderately to retain the original text footprint.
   if el.tag in (NS+'text',NS+'tspan') and len(after)>len(before)*1.12 and font>0:
    ratio=max(.65,min(1.0,len(before)/len(after)*1.04))
    if ratio<.96:el.set('font-size',f'{font*ratio:.2f}');stats['resized']+=1
   if CYR.search(after):stats['contains_cyrillic']+=1
  for child in el:rec(child,font)
 rec(root)
 content=ET.tostring(root,encoding='unicode');check_svg(content)
 dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(content+'\n','utf8',newline='\n');return stats

def build():
 data=json.loads((EN/'translations.json').read_text('utf8'));cache=data['translations']; lab_fields=json.loads((EN/'lab-fields.json').read_text('utf8')); registry=json.loads((C/'registry.json').read_text('utf8'));items=registry['artifacts'];index={x['id']:x for x in items}; OUT.mkdir(parents=True,exist_ok=True)
 css=(A/'reader.css').read_text('utf8')+'''\n.lang-switch{display:flex;gap:1rem;align-items:center}.lang-switch a{font-size:.95rem}.translation-note{font-size:.9rem;color:var(--soft);border-left:2px solid var(--rule);padding-left:.9rem;margin:1rem 0;max-width:74ch}.read-list li{padding:.6rem 0}.read-list small{margin-top:.25rem}.source-locator{color:var(--soft);font-size:.9rem}.lab-original{font-size:.95rem}'''
 js=(A/'reader.js').read_text('utf8').replace('Показано: ${found} из ${rows.length}','Showing ${found} of ${rows.length}').replace('Ничего не найдено','No matching items')
 title_overrides=dict(line.split('\t',1) for line in (EN/'titles.tsv').read_text('utf-8-sig').strip().splitlines());assert set(title_overrides)==set(index)
 summaries=dict(line.split('\t',1) for line in (EN/'summaries.tsv').read_text('utf-8-sig').strip().splitlines())
 previews={};stats=collections.Counter()
 for item in items:
  k=item['id'];p=RU/k/'content.json'
  if p.is_file():
   src=json.loads(p.read_text('utf8')); previews[k]={key:tr(v,cache) for key,v in src.items() if key!='figures'};previews[k]['title']=title_overrides[k];previews[k]['figures']=[]
   for n,f in enumerate(src['figures'],1):
    q={x:tr(f[x],cache) for x in ('title','caption','alt','source')};q['source_original']=f['source'];previews[k]['figures'].append(q)
    stats.update(localize_svg(RU/k/f'figure-{n}.svg',EN/k/f'figure-{n}.svg',cache));stats['svg']+=1
 def page(key,title,content,extra=''):
  en='index' if key=='index' else key; ru='../reader/'+en+'.html'; note='English edition · machine-translated preview; source reports retain their original language. The translation is preliminary and is not a mathematical verification.'
  doc=f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{esc(title)} · Research catalogue</title><style>{css}</style></head>
<body><header><a href="index.html">Formal Socionics · Research catalogue</a><div class="lang-switch"><span lang="en">EN</span><a href="{ru}" hreflang="ru" lang="ru">RU · Русский</a></div></header><p class="translation-note">{note}</p><main>{content}</main><script>{js}</script>{extra}</body></html>'''
  (OUT/(key+'.html')).write_text(doc+'\n','utf8',newline='\n')
 def card_title(a):return historical_card(a['id']) or (title_overrides[a['id']] if a['id'] not in previews else tr(a['title'],cache))
 options=''.join(f'<option value="{esc(t["id"])}">{esc(FINAL.get(t["id"],tr(t["label"],cache)))}</option>' for t in sorted(registry['topics'],key=lambda t:FINAL.get(t['id'],t['id'])))
 rows=[]
 for a in items:
  k=a['id'];p=previews.get(k);original=card_title(a);title=p['title'] if p else original; labels=' · '.join(FINAL.get(t,t) for t in a['topics']); status=f'Figures: {len(p["figures"])}' if p else 'Illustrations pending';lab=(A/'labs'/f'{k}.js').is_file()
  if lab:status+=' · Interactive demo'
  rows.append(f'<li data-id="{k}" data-topics="{esc(" ".join(a["topics"]))}" data-lab="{int(lab)}"><a href="{k}.html"><span class="number">{k}</span><span>{esc(title)}<small>{esc(original) if title!=original else ""}</small><small>{esc(labels)}</small></span><small>{esc(status)}</small></a><span hidden>{esc(a["kind"])} {esc(a["title"])}</span></li>')
 page('index','Research catalogue',f'''<h1>Research catalogue</h1><div hidden id="filters" role="search"><input type="search" aria-label="Search catalogue" placeholder="Title, topic or ID"><select id="topic" aria-label="Topic"><option value="">All topics</option>{options}</select><label><input id="labs-only" type="checkbox"> Interactive demonstrations</label><button>Reset</button></div><p role="status">Total: {len(items)}</p><p class="translation-note">{len(previews)} illustrated previews; {len(items)-len(previews)} newer cards with summaries but no illustrations. <a href="{md_link('catalog/en/README.md')}">Earlier English Markdown edition (52 cards)</a>.</p><ul>{''.join(rows)}</ul>''')
 for i,a in enumerate(items):
  k=a['id'];p=previews.get(k);title=p['title'] if p else card_title(a); links=''.join(file_link(f,k) for f in sources(a,index)); nav=['<a href="index.html">Catalogue</a>']
  if i:nav.insert(0,f'<a rel="prev" href="{items[i-1]["id"]}.html">← {items[i-1]["id"]}</a>')
  if i+1<len(items):nav.append(f'<a rel="next" href="{items[i+1]["id"]}.html">{items[i+1]["id"]} →</a>')
  nav='<nav aria-label="Research navigation">'+''.join(nav)+'</nav>'
  history=f'<a href="{esc(md_link(f"catalog/en/artifacts/{k}/card.md",k))}">Earlier English card (historical edition)</a>' if historical_card(k) else ''
  footer=f'<footer id="materials"><h2>Materials</h2><p>{esc(card_title(a))}</p><a href="{esc(original_card_link(k))}">Original catalogue card (Russian)</a>{history}{links}</footer>'
  if p:
   figs=[]
   for j,f in enumerate(p['figures'],1):
    url=f'../previews-en/{k}/figure-{j}.svg'; ru=f'../previews/{k}/figure-{j}.svg'
    figs.append(f'<figure><h2><span class="number">Fig. {j}</span> {esc(f["title"])}</h2><a class="expand" href="{url}"><img src="{url}" alt="{esc(f["alt"])}"><span>View full-size diagram</span></a><figcaption>{esc(f["caption"])}<small>Source (original reference): {esc(f["source_original"])}</small><small><a href="{ru}">Original-language diagram</a></small></figcaption></figure>')
   method=''.join(f'<h2>{label}</h2><p>{esc(p[field])}</p>' for field,label in [('method','Method'),('result','Result'),('limits','Scope and limitations')] if p.get(field))
   if p.get('open'):method+='<h2>Open questions</h2><p>'+esc(p['open'])+'</p>'
   method+='<details class="audit"><summary>Sources and scope of checks</summary>'+''.join(f'<p>{esc(p[x])}</p>' for x in ('reading','check') if p.get(x))+'</details>'
   lab=(A/'labs'/f'{k}.js').is_file(); lab_note=''; extra=''
   if lab:
    lab_note=f'<p class="lab-original">Interactive demonstration · translated labels; generated annotations may retain their source terminology. <a href="../reader/{k}.html#lab">Russian original</a>.</p><section id="lab"></section>'
    source_js=(A/'labs'/f'{k}.js').read_text('utf8'); assert '</script' not in source_js.lower()
    labels={v:tr(v,cache) for v in lab_fields[k]}; labels.update(dict(zip('ИЛЭ СЭИ ЭСЭ ЛИИ ЭИЭ ЛСИ СЛЭ ИЭИ ЛИЭ ЭСИ СЭЭ ИЛИ ИЭЭ СЛИ ЛСЭ ЭИИ ЧИ БИ ЧС БС ЧЛ БЛ ЧЭ БЭ'.split(),'ILE SEI ESE LII EIE LSI SLE IEI LIE ESI SEE ILI IEE SLI LSE EII Ne Ni Se Si Te Ti Fe Fi'.split()))); labels.update({'и':'and','или':'or','из':'of','затем в':'then in','По всем восьми позициям композиция даёт π типа':'Across all eight function indices, composition gives π of type','После':'After','идёт пара':'is followed by the pair','Шаг':'Step','Неподвижных классов (↺):':'Fixed classes (↺):','Расстояние по кругу':'Cyclic distance','четырёх мест':'four indices','Оба признака сохраняются':'Both traits are preserved','Для каждой':'For each','первых позиций':'initial function indices','по модулю':'modulo','столбец':'column','Угол':'Corner','поэтому для силы берём':'so for strength we take'})
    if k=='A0093':labels.update({'С':'N','В':'E','Ю':'S','З':'W'})
    payload=json.dumps(labels,ensure_ascii=False).replace('<','\\u003c')
    extra='<script>'+source_js+'</script><script>window.__EN_LAB_LABELS__='+payload+';</script><script>'+ (A/'lab-localize-en.js').read_text('utf-8-sig')+'</script>'
   dialog='<dialog aria-label="Diagram viewer"><div class="tools"><button aria-label="Zoom out">−</button><button>100%</button><button aria-label="Zoom in">+</button><button>Fit width</button><button autofocus>Close</button></div><div class="canvas" tabindex="0"></div></dialog>'
   page(k,title,f'<article>{nav}<div class="jumps"><span class="number">{k}</span> · <a href="#materials">Materials</a></div><h1>{esc(title)}</h1><p>{esc(p["lead"])}</p>{lab_note}{"".join(figs)}{method}{footer}{nav}</article>{dialog}',extra)
  else:
   summary=summaries[k]; res='<li>'+esc(summary)+'<small>'+esc(tr(a.get('reported_results',[{}])[0].get('basis',''),cache))+'</small></li>'; lim=''.join('<li>'+esc(tr(r,cache))+'</li>' for r in a.get('limitations',[]))
   page(k,title,f'<article>{nav}<span class="number">{k}</span><h1>{esc(title)}</h1><p class="translation-note">Illustrations pending. Substantive verification is pending.</p><h2>Reported results</h2><ul class="read-list">{res}</ul><h2>Limitations</h2><ul class="read-list">{lim}</ul>{footer}{nav}</article>')
 print(json.dumps({'cards':len(items),'illustrated':len(previews),'translation_fields':len(cache),'diagram_text':dict(stats)},indent=2))

if __name__=='__main__':build()
