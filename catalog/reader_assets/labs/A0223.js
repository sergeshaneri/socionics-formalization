(() => {
  const root = document.getElementById('lab');
  if (!root) return;
  // markdown таблицы.md, 72–89: аргументы в порядке Чурюмова.
  const rows = [
    ["ИЛЭ", "Тождество", "15628437"],
    ["СЭИ", "Дуальность", "51264873"],
    ["ЭСЭ", "Активация", "62153784"],
    ["ЛИИ", "Зеркальные", "26517348"],
    ["ЭИЭ", "Приём заказа", "84153762"],
    ["ЛСИ", "Приём контроля", "48517326"],
    ["СЛЭ", "Деловые", "37628415"],
    ["ИЭИ", "Миражные", "73264851"],
    ["ЛИЭ", "Квазитождество", "84371562"],
    ["ЭСИ", "Конфликт", "48735126"],
    ["СЭЭ", "Суперэго", "37846215"],
    ["ИЛИ", "ПП", "73482651"],
    ["ИЭЭ", "Родственные", "15846237"],
    ["СЛИ", "Полудуальность", "51482673"],
    ["ЛСЭ", "Передача заказа", "62371584"],
    ["ЭИИ", "Передача контроля", "26735148"]
  ];
  const F = [...'12345678'];
  const T = rows.map(r => r[0]);
  const images = rows.map(r => F.map(i => r[2]['15628437'.indexOf(i)]).join(''));
  const at = (h, i) => images[h][i - 1];
  const product = (g, h) => images.indexOf([...images[h]].map(i => at(g, i)).join(''));
  root.innerHTML = `<style>
    #lab {background:linear-gradient(130deg,#1d172e,#120f1d);border:1px solid #34294e;border-radius:14px;padding:clamp(12px,2vw,22px);font:400 18px/1.45 'Segoe UI',sans-serif;color:#f0eef5;display:grid;gap:12px}
    #lab h2 {margin:0;font:400 24px/1.2 'Segoe UI',sans-serif}
    #lab .row {display:flex;flex-wrap:wrap;gap:8px;align-items:center}
    #lab button,#lab select {font:inherit;min-height:44px;border:1px solid #594975;border-radius:9px;background:#191426;color:#f0eef5;padding:6px 9px;cursor:pointer;max-width:100%}
    #lab select {flex:1;min-width:min(220px,100%)}
    #lab button:hover,#lab select:hover {border-color:#c7a7ff}
    #lab :focus-visible {outline:2px solid #82dfec;outline-offset:2px}
    #lab .cycles {display:flex;gap:7px;flex-wrap:wrap;margin-top:7px}
    #lab .cycles button {white-space:nowrap;padding:5px 8px;font-size:17px}
    #lab .cycles [aria-pressed=true] {border-color:#c7a7ff;background:#392956;box-shadow:inset 0 -3px #c7a7ff}
    #lab .cycles span {color:#82dfec}
    #lab .note {color:#c4bed4;font-size:17px}
    #lab .path {color:#82dfec;border-top:1px solid #49395f;padding-top:10px}
  </style>
  <h2>Циклы одного оператора ИТО</h2>
  <div class="row"><label for="op223">Оператор g</label><select id="op223">${rows.map(([t,name],i) => `<option value="${i}">${name}</option>`).join('')}</select><button type="button" class="next">Следующий оператор</button></div>
  <p>Типу t отвечает h = t ∘ ИЛЭ⁻¹. На типах g действует слева: gh = g ∘ h. Сначала применяем h, затем g. На позициях g переносит каждый аспект из ИЛЭ в целевую модель.</p>
  <div class="note">Выберите цикл. Знак ↩ замыкает его на первом элементе, ↺ отмечает неподвижную точку.</div>
  <div>Типы T · 16<div class="cycles types"></div></div>
  <div>Позиции функций F · 8<div class="cycles positions"></div></div>
  <div aria-live="polite" aria-atomic="true"><div class="path"></div><div class="result"></div></div>
  <div class="note">Показаны орбиты степеней g. На рис. 1 действуют целые подгруппы порядка 8. Источники: § 3, (2)–(5); «Модели А для всех 16 ТИМов», таблица ИТО.</div>`;
  const get = s => root.querySelector(s);
  const select = get('select');
  select.value = '12';
  let h = 0;
  function highlight() {
    const g = +select.value, k = product(g,h), i = at(h,1);
    for (const b of root.querySelectorAll('[data-cycle]')) {
      const x = b.parentElement.matches('.types') ? T[h] : i;
      b.setAttribute('aria-pressed', b.dataset.cycle.split(' ').includes(x));
    }
    get('.path').textContent = `t → g·t : ${T[h]} → ${T[k]}   ·   h(1) → g(h(1)) : ${i} → ${at(g,i)}`;
    const fixed = F.filter(x => at(g,x) === x);
    get('.result').textContent = `Сопоставляем типу позицию ЧИ: в ИЛЭ это 1. ${g === 0 ? 'Тождество оставляет на месте все типы и позиции.' : 'Ни один тип не остаётся на месте. ' + (fixed.length ? 'Неподвижные позиции: ' + fixed.join(', ') + '.' : 'Все позиции также меняются.')}`;
  }
  function draw(target, points, move, lift) {
    const panel = get(target), seen = new Set();
    panel.replaceChildren();
    for (const start of points) {
      if (seen.has(start)) continue;
      const cycle = [];
      for (let x = start; !seen.has(x); x = move(x)) {
        seen.add(x);
        cycle.push(x);
      }
      const b = document.createElement('button');
      b.type = 'button';
      b.dataset.cycle = cycle.join(' ');
      b.innerHTML = cycle.join('<span> → </span>') + `<span> ${cycle.length === 1 ? '↺' : '↩'}</span>`;
      b.setAttribute('aria-label', 'Цикл: ' + [...cycle,start].join(' → '));
      b.onclick = () => { h = lift(start); highlight(); };
      panel.append(b);
    }
  }
  function render() {
    const g = +select.value;
    draw('.types',T,t => T[product(g,T.indexOf(t))],t => T.indexOf(t));
    draw('.positions',F,i => at(g,i),i => images.findIndex(row => row[0] === i));
    highlight();
  }
  select.onchange = render;
  get('.next').onclick = () => { select.selectedIndex = (select.selectedIndex + 1) % rows.length; render(); };
  render();
})();
