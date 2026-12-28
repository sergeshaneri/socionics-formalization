;(() => {
  'use strict';
  const lab = document.getElementById('lab');
  if (!lab || lab.childElementCount) return;
  // z^b r^k s^e encoded as 8b + k + 4e.
  function mul(a,b) {
    return ((a^b)&12) | ((a + (a&4 ? -b : b)) & 3);
  }
  const word = a => ((a&8?'z':'') + ['', 'r', 'r²', 'r³'][a&3] + (a&4?'s':'')) || '1';
  const reps = [0,9,2,11,8,1,10,3];
  const ops = [4,5,12,13,1,8];
  const names = ['Родственные','Активация','Полудуальность','Зеркальные','Передача заказа','Дуальность'];
  const buttons = (items,key,label) => items.map((a,i)=>`<button type="button" data-${key}="${i}">${label(a,i)}</button>`).join('');
  lab.innerHTML = `<style>
  #lab{background:linear-gradient(145deg,#201931,#141020);border:1px solid #45365e;border-radius:14px;padding:clamp(12px,2vw,24px);margin:2rem auto;font:350 18px/1.45 'Segoe UI',sans-serif;color:#f0eef5;display:grid;gap:12px;container-type:inline-size}
  #lab .line{display:grid;gap:7px;grid-template-columns:repeat(4,1fr)}
  #lab .pick{grid-template-columns:repeat(6,1fr)}
  #lab .map{grid-template-columns:repeat(8,1fr)}
  #lab button{font:inherit;color:inherit;border:1px solid #544369;background:#171222;border-radius:10px;padding:6px 2px;min-height:44px;cursor:pointer}
  #lab button[aria-pressed=true]{background:#382952;border-color:#c7a7ff}
  #lab button[aria-pressed=true]::before{content:'✓ ';color:#c7a7ff}
  #lab button:hover,#lab button:focus-visible{outline:2px solid #82dfec;outline-offset:1px}
  #lab .fixed,#lab .math{color:#82dfec}
  #lab .note{color:#c4bed4}
  #lab .proof{padding-top:10px;border-top:1px solid #544369}
  #lab .title{font-size:22px;color:#c7a7ff}
  @container(max-width:760px){#lab .line{grid-template-columns:repeat(2,1fr)}#lab .pick{grid-template-columns:repeat(3,1fr)}#lab .map{grid-template-columns:repeat(4,1fr)}}
  @container(max-width:440px){#lab .map button[aria-pressed=true]::before{content:none}#lab .map button[aria-pressed=true]{box-shadow:inset 0 -3px #c7a7ff}}
  </style>
  <div class="title">Как меняются восемь классов G/H</div>
  <div>Стабилизатор H = {1, h} базовой точки. Выберите h:</div>
  <div class="line">${buttons(ops.slice(0,4),'h',(a,i)=>word(a)+'<br>'+names[i])}</div>
  <div>Умножение слева: gH → (xg)H. Выберите x:</div>
  <div class="line pick">${buttons(ops,'a',(a,i)=>`<span title="${names[i]}">${word(a)}</span>`)}</div>
  <div class="status" aria-live="polite"></div>
  <div class="line map">${buttons(reps,'x',()=> '')}</div>
  <div class="math" aria-live="polite"></div>
  <div class="note">Выберите стрелку, чтобы увидеть оба произведения. Номера совпадают с позициями модели А при h = s. В остальных случаях это номера классов.</div>
  <div class="proof">При H = ⟨s⟩ элемент s фиксирует 1, 3, 5, 7. При H = ⟨rs⟩ он меняет местами четыре пары. Перенумерация сохраняет число неподвижных точек, поэтому при фиксированном имени s эти действия неэквивалентны.</div>
  <div class="note">G = D₄ × C₂. Для вычисления используем sr = r⁻¹s, r⁴ = s² = z² = 1; z центральный. A0057, §§ 2–4, 7.1; таблица ИТО.</div>`;
  let h=0,a=0,k=0;
  const get = s=>lab.querySelector(s);
  function draw(){
    const x=ops[a], t=ops[h];
    const pairs=reps.map(g=>[g,mul(g,t)]);
    const images=pairs.map(pair=>pair.map(v=>mul(x,v)));
    const dest=images.map(([v])=>pairs.findIndex(p=>p.includes(v)));
    lab.querySelectorAll('button').forEach(b=>{
      const d=b.dataset;
      b.setAttribute('aria-pressed',String(+d.h===h || +d.a===a || +d.x===k));
      if(d.x!==undefined){
        const i=+d.x,j=dest[i];
        b.dataset.to=j+1;
        b.classList.toggle('fixed',i===j);
        b.textContent=`${i+1}${i===j?' ↺':' → '+(j+1)}`;
        b.setAttribute('aria-label',`Класс ${i+1} переходит в ${j+1}`);
      }
    });
    get('.status').textContent=`${word(x)} · ${names[a]}. Неподвижных классов (↺): ${dest.filter((j,i)=>i===j).length} из 8.`;
    const pair=p=>`{${p.map(word).join(', ')}}`;
    get('.math').textContent=`${k+1} → ${dest[k]+1} :  ${word(x)} · ${pair(pairs[k])} = ${pair(images[k])}`;
  }
  lab.addEventListener('click',e=>{
    const b=e.target.closest('button'); if(!b)return;
    const d=b.dataset;
    if(d.h!==undefined)h=+d.h;
    if(d.a!==undefined)a=+d.a;
    if(d.x!==undefined)k=+d.x;
    draw();
  });
  draw();
})();
