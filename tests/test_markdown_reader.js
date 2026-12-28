const assert = require('node:assert/strict');
const path = require('node:path');
const fs = require('node:fs');
const root = path.resolve(__dirname, '..');
const assets = path.join(root, 'catalog', 'markdown_assets');
const r = require(path.join(assets, 'markdown.js'));
const md = require(path.join(assets, 'vendor', 'markdown-it.min.js'));
const tm = require(path.join(assets, 'vendor', 'texmath.js'));
const katex = require(path.join(assets, 'vendor', 'katex.min.js'));
const render = s => r.renderMarkdown(s, md, tm, katex);
const count = s => (s.match(/class="katex"/g) || []).length;
const tick = String.fromCharCode(96);
const fence = tick.repeat(3);
const samples = [
  ['$x_1^2+1$', 1],
  ['$$\\sum_{i=1}^{n}i$$', 1],
  ['\\(\\mathbb R^2\\)', 1],
  ['\\[\\begin{aligned}a&=b\\\\ c&=d\\end{aligned}\\]', 1],
  ['$$f(x)=\\begin{cases}1&x>0\\\\0&x\\le0\\end{cases}$$', 1],
  ['\\begin{align}a&=b\\\\c&=d\\end{align}', 1],
  [fence+'math\nx_i^2\n'+fence,1],
  [tick+'$x^2$'+tick+' and '+tick+'\\(b\\)'+tick+'\n\n'+fence+'python\n# $$x$$\n'+fence,0],
  ['Escaped \\$5 and \\$10',0],
  ['$\\frac{1}{2}$ and \\( y_i \\)',2]
];
for (const [input, expected] of samples) {
  const output=render(input);
  assert.equal(count(output),expected, input + '\n' + output.slice(0,200));
}
const complex=render('# Пример\n\n## Тест — раздел\n\n| A | B |\n| --- | --- |\n| $a_i$ | B |\n\n[link](../x.md#section)\n\n## Тест — раздел');
assert.ok(/<table\b/.test(complex));
assert.ok(complex.includes('id="тест-раздел"'));
assert.ok(complex.includes('id="тест-раздел-1"'));
assert.ok(complex.includes('href="../x.md#section"'));
assert.ok(complex.includes('data-md-start'));
const hostile = render('<script>alert(1)</script>\n\n[bad](javascript:alert(1))\n\n![bad](data:image/svg+xml,x)\n\n$\\href{javascript:alert(1)}{X}$');
assert.ok(!hostile.includes('<script>'));
assert.ok(!hostile.includes('href="javascript:'));
assert.ok(!hostile.includes('src="data:'));

const base = new URL('https://shaneri.ru/socionics-formalization/');
const viewer = new URL('catalog/markdown.html', base);
const source = r.sourceURL('agent-researches/space + имя.md',base);
const allow = new Set(['agent-researches/space + имя.md','agent-researches/другой.md','sources/primary/data.md']);
const examples = [
  '/private.md','//example.org/a.md','../x.md','agent-researches/../x.md','agent-researches\\x.md','agent-researches/.hidden/x.md','agent-researches/x.zip'
];
for (const p of examples) assert.equal(r.validPath(p),false,p);
assert.ok(r.validPath('agent-researches/space + имя.md'));
const link = r.resolveLink('другой.md#раздел',source,base,allow,viewer,'en','A0257');
const target = new URL(link.href);
assert.equal(target.searchParams.get('file'),'agent-researches/другой.md');
assert.equal(target.searchParams.get('lang'),'en');
assert.equal(target.searchParams.get('back'),'A0257');
assert.equal(decodeURIComponent(target.hash),'#раздел');
assert.equal(r.resolveLink('javascript:alert(1)',source,base,allow,viewer,'ru',''),null);
assert.equal(r.resolveLink('https://outside.example/x.svg',source,base,allow,viewer,'ru','').image,false);
assert.equal(r.resolveLink('../sources/figure.svg',source,base,allow,viewer,'ru','').image,true);

const reports=[
  'agent-researches/future-research/W0024b/W0024(1).md',
  'agent-researches/future-research/R0009/R0009.md',
  'agent-researches/2026-09-06-octochotomies.md',
  'agent-researches/2026-09-06_tetrahotoimii-Reinin-TM_zerkalnye-invarianty-2to4.md'
];
for(const f of reports){
  const text=fs.readFileSync(path.join(root,f),'utf8');
  const html=render(text);
  assert.ok(count(html)>0, f);
  console.log(f + ': '+count(html)+' rendered expressions; '+(html.match(/katex-error/g)||[]).length+' unsupported-tex fallbacks');
}
console.log('Markdown, formulas, escapes, code, tables, headings, safety and links: OK');
