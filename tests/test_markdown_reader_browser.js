const { chromium } = require(process.env.PLAYWRIGHT_MODULE || 'playwright-core');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const http = require('node:http');
const root = path.resolve(__dirname,'..');
const types = { '.html':'text/html; charset=utf-8', '.js':'text/javascript; charset=utf-8',
  '.json':'application/json', '.css':'text/css', '.md':'text/plain; charset=utf-8',
  '.woff2':'font/woff2', '.woff':'font/woff', '.ttf':'font/ttf', '.svg':'image/svg+xml' };
const prefix = '/socionics-formalization/';
const server = http.createServer((req,res)=>{
  try {
    const pathname=new URL(req.url,'http://localhost').pathname;
    if (!pathname.startsWith(prefix)) {res.writeHead(404);res.end();return;}
    const relative=decodeURIComponent(pathname.slice(prefix.length));
    let f=path.resolve(root,relative);
    if (f !== root && !f.startsWith(root+path.sep)) {res.writeHead(403);res.end();return;}
    if(fs.statSync(f).isDirectory()) f=path.join(f,'index.html');
    res.setHeader('Content-Type',types[path.extname(f)] || 'application/octet-stream');
    fs.createReadStream(f).pipe(res);
  } catch(_){res.writeHead(404);res.end();}
});
(async()=>{
  server.listen(0,'127.0.0.1'); await new Promise(r=>server.once('listening',r));
  const base='http://127.0.0.1:'+server.address().port+prefix;
  const browser=await chromium.launch({executablePath:process.env.CHROME_PATH,headless:true});
  try {
    const page=await browser.newPage({viewport:{width:1366,height:900}});
    let errors=[];
    page.on('pageerror',e=>errors.push(String(e)));
    page.on('console',msg=>{if(msg.type()==='error' && !msg.text().includes('404'))errors.push(msg.text())});
    page.on('response',res=>{if(res.status()>=400 && !res.url().endsWith('/favicon.ico'))errors.push(res.status()+' '+res.url())});
    await page.goto(base+'catalog/reader/A0244.html');
    const link=page.locator('footer a[href*="markdown.html"][href*="W0024"]').first();
    await link.waitFor();
    await link.click();
    await page.locator('#document .katex').first().waitFor();
    const numbers=await page.locator('#document').evaluate(e=>({
      math:e.querySelectorAll('.katex').length, tables:e.querySelectorAll('table').length,
      width:e.getBoundingClientRect().width, bodyWidth:document.documentElement.scrollWidth
    }));
    assert.ok(numbers.math>100,JSON.stringify(numbers));
    assert.ok(numbers.tables>0,JSON.stringify(numbers));
    assert.ok(numbers.width<=800.5,JSON.stringify(numbers));
    assert.equal(await page.locator('#original').isVisible(),true);
    assert.equal(await page.locator('#download').isVisible(),true);
    assert.ok((await page.locator('#back').getAttribute('href')).endsWith('reader/A0244.html'));
    assert.equal(await page.locator('#status').isVisible(),false);
    await page.locator('#toc summary').click();
    const toc=page.locator('#toc-links a').first();
    await toc.click();
    assert.ok(new URL(page.url()).hash);
    if(process.env.SCREENSHOT_PATH) await page.screenshot({path:process.env.SCREENSHOT_PATH});
    await page.setViewportSize({width:390,height:844});
    assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1));
    await page.locator('#language').click();
    await page.locator('#document .katex').first().waitFor();
    assert.equal(await page.locator('html').getAttribute('lang'),'en');
    assert.ok((await page.locator('#download').textContent()).includes('Download'));
    assert.ok((await page.locator('#back').getAttribute('href')).includes('reader-en/'));
    assert.equal(errors.length,0,errors.join('\n'));
    console.log('Desktop and mobile user flow:',numbers,'English controls and anchor OK');
    await page.goto(base+'catalog/markdown.html?file=..%2Fprivate.md');
    await page.locator('#status.error').waitFor();
    assert.equal(await page.locator('#document').textContent(),'');
    console.log('Rejected disallowed path, no source loaded.');
  } finally { await browser.close(); server.close(); }
})().catch(e=>{console.error(e);server.close();process.exitCode=1;});
