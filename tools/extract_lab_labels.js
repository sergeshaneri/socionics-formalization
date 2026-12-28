// Extract only JS string literals and literal portions of templates; never alter executable code.
const fs = require('fs'), path = require('path'), acorn=require(process.argv[2]);
const folder=path.join(__dirname,'../catalog/reader_assets/labs');
const out={};
for (const name of fs.readdirSync(folder).filter(x=>x.endsWith('.js'))) {
 const ast=acorn.parse(fs.readFileSync(path.join(folder,name),'utf8'),{ecmaVersion:'latest',sourceType:'script'}), vals=new Set;
 function walk(x) { if(!x||typeof x!=='object')return;
  if(x.type==='Literal'&&typeof x.value==='string')vals.add(x.value);
  if(x.type==='TemplateElement'&&x.value.cooked)vals.add(x.value.cooked);
  for(const v of Object.values(x)) Array.isArray(v)?v.forEach(walk):walk(v);
 }
 walk(ast);out[name.slice(0,-3)]=[...vals].filter(v=>/[А-Яа-яЁё]/u.test(v));
}
process.stdout.write(JSON.stringify(out));
