/* English labels only: original lab scripts, arithmetic and control values are unchanged. */
(() => {
  const lab=document.getElementById('lab'); if(!lab) return;
  const dict=window.__EN_LAB_LABELS__ || {};
  const escRE=s=>s.replace(/[.*+?^${}()|[\]\\]/g,'\\$&').replace(/\s+/g,'\\s+');
  const keys=Object.keys(dict).filter(k=>k.trim()).sort((a,b)=>b.length-a.length);
  if(!keys.length) return;
  const rx=new RegExp('(?<![\\p{L}\\p{N}])(?:'+keys.map(escRE).join('|')+')(?![\\p{L}\\p{N}])','gu');
  const translate=s=>s.replace(rx,m=>dict[m.replace(/\s+/g,' ')]??m);
  const cyr=/[А-Яа-яЁё]/u;
  let observer;
  function localize() {
    if(observer) observer.disconnect();
    // Preserve the computational option value when the source omitted a value attribute.
    for(const o of lab.querySelectorAll('option:not([value])'))o.setAttribute('value',o.value);
    const walker=document.createTreeWalker(lab,NodeFilter.SHOW_TEXT); let node;
    while((node=walker.nextNode())) {
      if(!node.parentElement || ['SCRIPT','STYLE'].includes(node.parentElement.tagName))continue;
      if(cyr.test(node.data)){const v=translate(node.data);if(v!==node.data)node.data=v;}
    }
    for(const el of [lab,...lab.querySelectorAll('[title],[aria-label],[placeholder],[alt]')]) {
      for(const a of ['title','aria-label','placeholder','alt']){const v=el.getAttribute(a);if(v&&cyr.test(v)){const en=translate(v);if(en!==v)el.setAttribute(a,en);}}
    }
    if(observer)observer.observe(lab,{subtree:true,childList:true,characterData:true,attributes:true,attributeFilter:['title','aria-label','placeholder','alt']});
  }
  observer=new MutationObserver(localize); localize();
})();
