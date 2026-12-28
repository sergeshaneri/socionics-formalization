"""Verify generated English reader cardinality, source links and SVG preservation."""
import collections, html.parser, json, pathlib, re, unittest, urllib.parse, xml.etree.ElementTree as ET
ROOT=pathlib.Path(__file__).resolve().parents[1]; C=ROOT/'catalog'; PAGES=C/'reader-en'
class Parser(html.parser.HTMLParser):
 def __init__(self):super().__init__(convert_charrefs=True); self.ids=[];self.links=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if 'data-id' in a:self.ids.append(a['data-id'])
  for k in ('href','src'):
   if k in a:self.links.append(a[k])
class EnglishCatalogue(unittest.TestCase):
 def test_links(self):
  ids={a['id'] for a in json.loads((C/'registry.json').read_text('utf8'))['artifacts']};pages=list(PAGES.glob('*.html')); self.assertEqual({p.stem for p in pages},ids|{'index'})
  for p in pages:
   parser=Parser();text=p.read_text('utf8');parser.feed(text);self.assertIn('<html lang="en">',text)
   if p.stem=='index':self.assertEqual(set(parser.ids),ids)
   for link in parser.links:
    if link.startswith('#'):continue
    u=urllib.parse.urlsplit(link);dest=(p.parent/urllib.parse.unquote(u.path)).resolve()
    if dest.name=='markdown.html':
     params=urllib.parse.parse_qs(u.query);target=(ROOT/params.get('file',[''])[0]).resolve();self.assertTrue(target.is_relative_to(ROOT.resolve()) and target.is_file() and target.suffix.lower()=='.md',(p,link));self.assertEqual(params.get('lang'),['en'])
    else:self.assertTrue(dest.exists(),(p,link))
 def test_figures(self):
  for src in (C/'previews').rglob('*.svg'):
   dst=C/'previews-en'/src.relative_to(C/'previews');aa=list(ET.parse(src).getroot().iter());bb=list(ET.parse(dst).getroot().iter());self.assertEqual(len(aa),len(bb),src)
   for a,b in zip(aa,bb):
    self.assertEqual(a.tag,b.tag,src)
    if re.search('[А-Яа-яЁё]',a.text or ''):
     self.assertNotRegex(b.text or '',r'[А-Яа-яЁё]');self.assertEqual({k:v for k,v in a.attrib.items() if k!='font-size'},{k:v for k,v in b.attrib.items() if k!='font-size'});self.assertFalse(collections.Counter(re.findall(r'\d+',a.text or ''))-collections.Counter(re.findall(r'\d+',b.text or '')),(src,a.text,b.text))
    else:self.assertEqual((a.attrib,a.text),(b.attrib,b.text),src)
 def test_cache(self):
  data=json.loads((C/'previews-en/translations.json').read_text('utf8'))['translations'];rx=re.compile(r'[¹²³⟨⟩⟪⟫Α-Ωα-ω₀-₉⁰-ⁿᴀ-ᶿ∩∪⊕⊙⊗⊥∘→←↔⇒⇔≠≤≥≈≅≡∑∏√∈∉∂×÷±−=^]')
  for ru,en in data.items():
   self.assertFalse(collections.Counter(re.findall(r'\d+',ru))-collections.Counter(re.findall(r'\d+',en)),ru)
   self.assertFalse(collections.Counter(rx.findall(ru))-collections.Counter(rx.findall(en)),ru)
   self.assertNotRegex(en,r'\[\s*ZZ\d+|<x\d+>')
if __name__=='__main__':unittest.main()
