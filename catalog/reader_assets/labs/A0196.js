(() => {
  const lab = document.getElementById('lab');
  if (!lab) return;
  const points = [[34,92],[184,92],[266,32],[116,32],[34,262],[184,262],[266,202],[116,202]];
  const edges = ['12','23','34','41','56','67','78','85','15','26','37','48'];
  const generators = {d:'56781234', s:'34127856', m:'21436587', r:'14325876'};
  let group = 'r', p = 1;
  lab.innerHTML = `<style>
  #lab{container-type:inline-size;margin:2rem 0;padding:clamp(10px,2vw,22px);border:1px solid #34294e;border-radius:14px;background:linear-gradient(130deg,#201831,#12101b);font:400 18px/1.48 'Segoe UI',sans-serif;color:#f0eef5}
  #lab h2{font:400 23px/1.25 'Segoe UI',sans-serif;margin:0 0 12px}
  #lab .groups,#lab .layout,#lab .images{display:grid;gap:8px;grid-template-columns:repeat(2,minmax(0,1fr))}
  #lab button{font:inherit;padding:6px 2px;color:inherit;border-radius:10px}
  #lab button[aria-pressed=true]{background:#382956;border-color:#c7a7ff;color:#f0eef5}
  #lab button:hover,#lab button:focus-visible{outline:2px solid #82dfec;outline-offset:2px}
  #lab .layout{align-items:center;gap:16px;margin:16px 0}
  #lab .prism{position:relative;width:min(100%,340px);aspect-ratio:300/294;margin:auto}
  #lab svg{display:block;width:100%;height:100%;stroke:#9386b2;stroke-width:1.6;fill:none}
  #lab .prism button{position:absolute;transform:translate(-50%,-50%);width:54px;height:44px;border-radius:22px;background:#191426;color:#c4bed4}
  #lab .prism .orbit{background:#82dfec;color:#10121e;border-color:#82dfec}
  #lab .prism [aria-pressed=true]{box-shadow:0 0 0 3px #191426,0 0 0 5px #c7a7ff}
  #lab .images{grid-template-columns:repeat(4,1fr);gap:6px;margin:10px 0}
  #lab .images span{text-align:center;background:#13101f;border-radius:7px;padding:4px 0;color:#c7a7ff}
  #lab .images b{display:block;font-weight:400;color:#82dfec}
  #lab .note{font-size:17px;color:#c4bed4;border-top:1px solid #493962;padding-top:10px}
  @container(max-width:620px){#lab .layout{grid-template-columns:1fr;gap:10px}#lab .groups button{font-size:17px}#lab .groups span{display:block}}
  </style>
  <h2>Орбита позиции на призме</h2>
  <div class="groups" role="group" aria-label="Подгруппа H">
    <button type="button" data-group="m">Демократы <span>⟨d, s, m⟩</span></button>
    <button type="button" data-group="r">Иррационалы <span>⟨d, s, r⟩</span></button>
  </div>
  <div class="layout"><div class="prism" role="group" aria-label="Выберите позицию p">
    <svg viewBox="0 0 300 294" aria-hidden="true">${edges.map(pair => {
      const [a,b] = [...pair].map(i => points[i-1]);
      return `<path d="M${a}L${b}" ${pair.includes('8')?'stroke-dasharray="5 5"':''}/>`;
    }).join('')}</svg>
    ${points.map(([x,y],i)=>`<button type="button" data-p="${i+1}" style="left:${x/3}%;top:${y/2.94}%">${'ABCDEFGH'[i]} ${i+1}</button>`).join('')}
  </div><div aria-live="polite" aria-atomic="true" class="result"></div></div>
  <div class="note">Выберите вершину p. Кольцо отмечает её, бирюзовая заливка — все образы g(p). В произведении первым действует правый оператор. e — тождество, d — дуальность, s — суперэго, m — зеркальность, r — родство, b = sr — деловые. Здесь E₈ действует на позициях модели А. На типах обе подгруппы дают орбиты по восемь типов. Источник: A0196, §§ 1, 4–6.</div>`;
  function render() {
    const images = Array.from({length:8},(_,i)=>{
      const word = (i&4?'d':'')+(i&2?'s':'')+(i&1?group:'');
      const image = [...word].reduceRight((x,g)=>Number(generators[g][x-1]),p);
      return [word.replace('sr','b') || 'e',image];
    });
    const orbit = [...new Set(images.map(row=>row[1]))].sort();
    const fixed = images.filter(row=>row[1]===p).map(row=>row[0]);
    lab.querySelectorAll('[data-group]').forEach(el=>el.setAttribute('aria-pressed',el.dataset.group===group));
    lab.querySelectorAll('[data-p]').forEach(el=>{
      el.setAttribute('aria-pressed',Number(el.dataset.p)===p);
      el.classList.toggle('orbit',orbit.includes(Number(el.dataset.p)));
    });
    lab.querySelector('.result').innerHTML = `H · ${p} = {${orbit.join(', ')}}<br>${group==='m'?'Все позиции':p%2?'Акцептные позиции':'Продуктивные позиции'}
      <div class="images">${images.map(([g,x])=>`<span>${g}<b>↦ ${x}</b></span>`).join('')}</div>
      Стабилизатор ${p}: {${fixed.join(', ')}}<br>Размер орбиты: 8 / ${fixed.length} = ${orbit.length}`;
  }
  lab.addEventListener('click',event=>{
    const button = event.target.closest('button');
    if (!button) return;
    if (button.dataset.group) group = button.dataset.group;
    else p = Number(button.dataset.p);
    render();
  });
  render();
})();
