(() => {
  'use strict';
  const root = document.getElementById('lab');
  if (!root) return;
  // inputs.json: столбцы 2, 7, 4. Номера функций в обычном порядке.
  const I = {ЧИ:'111', БС:'010', ЧЭ:'100', БЛ:'001', ЧЛ:'101', БЭ:'000', ЧС:'110', БИ:'011'};
  const F = ['111','001','110','000','010','100','011','101'];
  const names = 'ЭСИ ЛСИ ЭИИ ЛИИ СЭИ СЛИ ИЭИ ИЛИ ЭСЭ ЛСЭ ЭИЭ ЛИЭ СЭЭ СЛЭ ИЭЭ ИЛЭ'.split(' ');
  const poles = [['Интроверсия','Экстраверсия'],['Рациональность','Иррациональность'],['Сенсорика','Интуиция'],['Этика','Логика']];
  const glyphs = {
    И:['#bba8e2','Интуиция','M14 3L26 25H2Z'], С:['#d8b68a','Сенсорика','M14 3a11 11 0 1 0 .01 0Z'],
    Л:['#88bcb6','Логика','M4 4H24V24H4Z'], Э:['#d49cad','Этика','M3 3H11V17H25V25H3Z']
  };
  const icon = a => {
    const [color,,path] = glyphs[a[1]];
    return `<svg aria-hidden="true" width="28" height="28" viewBox="0 0 28 28"><path d="${path}" stroke="${color}" stroke-width="2" stroke-linejoin="round" fill="${a[0]==='Ч'?'none':color}"/></svg>`;
  };
  const bits = [1,0,1,0], order = [1,2,4,3,6,5,7,8];
  let chosen = 'ЧЭ';
  const branch = a => I[a][1]==='1' ? 2 : 3;
  const address = a => [...I[a]].map((b,k)=>+(+b===bits[k===2?branch(a):k])).join('');
  const digit = b => `<span style="color:${+b?'#82dfec':'#c7a7ff'}">${b}</span>`;
  const code = s => [...s].map(digit).join('');
  root.innerHTML = `<style>
    #lab{container-type:inline-size;background:linear-gradient(125deg,#191426,#100e1b);border:1px solid #34294e;border-radius:14px;padding:clamp(10px,2vw,22px);margin:24px 0;font:400 17px/1.45 'Segoe UI',sans-serif;color:#f0eef5;font-variant-numeric:tabular-nums}
    #lab .headline{font-size:21px;margin-bottom:10px;color:#f0eef5}
    #lab button{font:inherit;cursor:pointer;border:1px solid #594975;background:#151122;color:#f0eef5;padding:7px;border-radius:9px;min-height:46px;display:flex;align-items:center;justify-content:center;gap:9px}
    #lab button:hover,#lab button[aria-pressed=true]{background:#32254a;border-color:#c7a7ff}
    #lab :focus-visible{outline:2px solid #82dfec;outline-offset:2px}
    #lab .traits,#lab .board,#lab .work{display:grid;gap:8px}
    #lab .traits{grid-template-columns:repeat(4,1fr)}
    #lab .work{grid-template-columns: minmax(250px,2fr) 3fr;gap:24px;margin:18px 0;align-items:center}
    #lab .board{grid-template-columns:1fr 1fr}
    #lab .board button{min-height:54px;background-color:transparent;border-color:transparent}
    #lab .board button:hover,#lab .board button[aria-pressed=true]{border-color:#c7a7ff;background:#302348}
    #lab .board span{color:#c4bed4;margin-right:6px}
    #lab .line{display:flex;justify-content:space-between;gap:6px;border-bottom:1px solid #34294e;padding:7px 0}
    #lab .result{margin-top:10px;font-size:19px}
    #lab .note,#lab details{color:#c4bed4}
    #lab summary{cursor:pointer;color:#c7a7ff;padding:10px 0}
    #lab .key{display:flex;gap:12px;flex-wrap:wrap;margin-bottom:8px}
    #lab .key span{display:flex;align-items:center;gap:6px}
    @container(max-width:790px){#lab .traits{grid-template-columns:1fr 1fr}}
    @container(max-width:570px){#lab .work{grid-template-columns:1fr;gap:14px}}
    @container(max-width:470px){#lab .traits{grid-template-columns:1fr}#lab .traits button{justify-content:start;padding-left:18px;gap:20px}}
  </style>
  <div class="headline">Модель А по признакам Юнга</div>
  <div class="traits">${poles.map(()=>'<button type="button"></button>').join('')}</div>
  <div class="work"><div><div class="headline" id="jung-type"></div><div class="board">${order.map(f=>`<button type="button" data-f="${f}"></button>`).join('')}</div></div>
  <div><div class="note">Выберите аспект в модели.</div><div class="trace" aria-live="polite" aria-atomic="true"></div></div></div>
  <div class="note">Слева от ⊙ стоит бит аспекта, справа — бит типа. При совпадении получаем ${digit(1)}, при различии — ${digit(0)}.</div>
  <details><summary>Обозначения и единственность позиции</summary>
  <div class="key">${Object.keys(glyphs).map(k=>`<span>${icon('Ч'+k)}${icon('Б'+k)} ${glyphs[k][1]}</span>`).join('')}</div>
  Ч — контур, Б — заливка. Модель t: I → F ставит каждому из восьми аспектов i в соответствие позицию t(i) от 1 до 8.
  <p>Профиль (v, n, u, l) задают столбцы типа 2, 15, 4, 8. Единицы означают экстраверсию, иррациональность, интуицию и логику. На аспектах и функциях читаем столбцы 2, 7, 4. Знак ∂ обозначает признак, индекс — столбец.</p>
  <p>Биты v и n действуют на обе четвёрки каждого разбиения. Бит u распределяет интуицию и сенсорику между сильными и слабыми позициями, l так же распределяет логику и этику. Сила 1 означает сильную позицию.</p>
  <p>В таблице F каждая тройка встречается один раз. Разные нальности после сравнения с n остаются разными. Внутри каждой нальности два других бита сохраняются или меняются на противоположные у всех четырёх аспектов одинаково. Поэтому адреса не повторяются.</p>
  Для этих таблиц и четырёх условий из 8! = 40 320 биекций подходят 16. Название типа служит подписью. Источник: A0227, inputs.json и summary.json; «Построение модели А по базису Юнга», §§ 4.1–4.5.</details>`;
  const buttons = [...root.querySelectorAll('.traits button')];
  const cells = [...root.querySelectorAll('.board button')];
  function draw(){
    const model = {};
    for(const a in I) model[F.indexOf(address(a))+1]=a;
    buttons.forEach((b,k)=>{
      b.innerHTML=`<span>${'vnul'[k]} = ${digit(bits[k])}</span> ${poles[k][bits[k]]}`;
      b.title=`Переключить на полюс «${poles[k][1-bits[k]]}»`;
    });
    cells.forEach((b,k)=>{
      const a=model[order[k]];
      b.innerHTML=`<span>${order[k]}</span>${icon(a)}${a}`;
      b.setAttribute('aria-pressed',String(a===chosen));
      b.onclick=()=>{chosen=a;draw();};
    });
    const profile=bits.join(''), addr=address(chosen), j=branch(chosen);
    root.querySelector('#jung-type').innerHTML=`${names[parseInt(profile,2)]} · ${code(profile)}`;
    root.querySelector('.trace').innerHTML=`<div class="result">${chosen} · ${code(I[chosen])}</div>
      ∂<sub>7</sub><sup>I</sup>(${chosen}) = ${I[chosen][1]}, поэтому для силы берём ${j===2?'интуицию (u)':'логику (l)'}.
      ${[0,1,j].map((k,m)=>`<div class="line"><span>${['Вертность','Нальность','Сила'][m]} (${ 'vnul'[k] })</span><span>${I[chosen][m]} ⊙ ${bits[k]} = ${digit(addr[m])}</span></div>`).join('')}
      <div class="result">Адрес ${code(addr)} → t(${chosen}) = ${F.indexOf(addr)+1}</div>`;
  }
  buttons.forEach((b,k)=>b.onclick=()=>{bits[k]^=1; draw();});
  draw();
})();
