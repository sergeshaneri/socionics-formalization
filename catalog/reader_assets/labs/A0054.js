;(() => {
  'use strict';
  const lab = document.getElementById('lab');
  if (!lab || lab.childElementCount) return;
  const indices = [0, 1, 2, 3];
  const mod = x => (x % 4 + 4) % 4;
  const sub = '₀₁₂₃';
  const pairs = ['ЧИ БС', 'ЧЭ БЛ', 'ЧС БИ', 'ЧЛ БЭ'];
  // markdown таблицы.md: тип, «Правые», позиции 1–8.
  const models = [
    'ИЛЭ 1 ЧИ БЛ ЧС БЭ БС ЧЭ БИ ЧЛ', 'СЭИ 1 БС ЧЭ БИ ЧЛ ЧИ БЛ ЧС БЭ',
    'ЭСЭ 0 ЧЭ БС ЧЛ БИ БЛ ЧИ БЭ ЧС', 'ЛИИ 0 БЛ ЧИ БЭ ЧС ЧЭ БС ЧЛ БИ',
    'ЭИЭ 1 ЧЭ БИ ЧЛ БС БЛ ЧС БЭ ЧИ', 'ЛСИ 1 БЛ ЧС БЭ ЧИ ЧЭ БИ ЧЛ БС',
    'СЛЭ 0 ЧС БЛ ЧИ БЭ БИ ЧЭ БС ЧЛ', 'ИЭИ 0 БИ ЧЭ БС ЧЛ ЧС БЛ ЧИ БЭ',
    'ЛИЭ 0 ЧЛ БИ ЧЭ БС БЭ ЧС БЛ ЧИ', 'ЭСИ 0 БЭ ЧС БЛ ЧИ ЧЛ БИ ЧЭ БС',
    'СЭЭ 1 ЧС БЭ ЧИ БЛ БИ ЧЛ БС ЧЭ', 'ИЛИ 1 БИ ЧЛ БС ЧЭ ЧС БЭ ЧИ БЛ',
    'ИЭЭ 0 ЧИ БЭ ЧС БЛ БС ЧЛ БИ ЧЭ', 'СЛИ 0 БС ЧЛ БИ ЧЭ ЧИ БЭ ЧС БЛ',
    'ЛСЭ 1 ЧЛ БС ЧЭ БИ БЭ ЧИ БЛ ЧС', 'ЭИИ 1 БЭ ЧИ БЛ ЧС ЧЛ БС ЧЭ БИ'
  ].map(row => {
    const [name, bit, ...m] = row.split(' ');
    const images = indices.map(j => [m[j], m[j + 4]]);
    const q = pairs.map(pair => images.findIndex(block => pair.split(' ').every(a => block.includes(a))));
    const k = q[0], e = 2 * Number(bit) - 1;
    if (k < 0 || q.some((j, i) => j !== mod(k + e * i))) throw Error(name);
    return {name, bit, m, q, k, e};
  });
  lab.setAttribute('aria-label', 'Переходы между дополнительными тактами');
  lab.innerHTML = `<style>
    #lab {container-type:inline-size;color-scheme:dark;margin:1.5rem auto;padding:clamp(10px,2vw,22px);background:linear-gradient(145deg,#191426,#0b0912);border:1px solid #34294e;border-radius:14px;color:#f0eef5;font:18px/1.48 'Segoe UI',sans-serif;box-shadow:inset 0 1px #ffffff0a}
    #lab h3 {font:600 22px/1.3 'Segoe UI',sans-serif;margin:0 0 14px;color:#f0eef5}
    #lab .controls,#lab .choice,#lab label {display:flex;align-items:center;flex-wrap:wrap;gap:6px}
    #lab .controls {gap:12px 20px;margin-bottom:16px}
    #lab button,#lab select {font:inherit;background:#191426;color:#f0eef5;border:1px solid #72618e;border-radius:10px;min-height:44px;padding:5px 9px;cursor:pointer}
    #lab button[aria-pressed=true] {background:#392957;border-color:#c7a7ff;box-shadow:inset 0 -3px #c7a7ff}
    #lab button:hover,#lab select:hover {border-color:#82dfec}
    #lab :focus-visible {outline:3px solid #82dfec;outline-offset:2px}
    #lab .steps {display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin:12px 0}
    #lab [data-j] {padding:10px 4px;background:#191426;border:1px solid #493969;border-radius:12px;text-align:center}
    #lab b {color:#c7a7ff;font-weight:600}
    #lab .route {color:#82dfec;font-variant-numeric:tabular-nums}
    #lab p {margin:.55em 0;color:#c4bed4;font:inherit}
    #lab summary {cursor:pointer;color:#c7a7ff;padding:9px 0}
    #lab details {border-top:1px solid #493969;margin-top:12px}
    @container (max-width:610px) {#lab .steps {grid-template-columns:repeat(2,1fr)}}
    @container (max-width:310px) {#lab .steps {grid-template-columns:1fr} #lab [data-j] {display:grid;grid-template-columns:1fr 1fr} #lab [data-j] b {grid-column:1/-1}}
  </style>
  <h3>Что следует за парой ЧИ и БС?</h3>
  <div class="controls">
    <label>Тип <select>${models.map(t => `<option>${t.name}</option>`).join('')}</select></label>
    <div class="choice" role="group" aria-label="Фаза">Фаза k ${indices.map(k => `<button type="button" data-k="${k}">${k}</button>`).join('')}</div>
    <div class="choice" role="group" aria-label="Полюс"><button type="button" data-e="1">Процесс</button><button type="button" data-e="-1">Результат</button></div>
  </div>
  <div class="answer" aria-live="polite" aria-atomic="true"></div>
  <div class="steps"></div>
  <div class="calculation"></div>
  <p>Стрелка ведёт к следующему такту F по модулю 4. Лаванда — пара аспектов A, циан — переход между тактами. Запись «4: БС» означает, что позицию 4 занимает БС. Внутри множеств порядок не важен.</p>
  <details><summary>Как получить формулу из модели А</summary>
    <p>В обозначениях отчёта m переводит восемь позиций в восемь аспектов. Для j от 0 до 3 берём дополнительный такт Fⱼ = {j + 1, j + 5}. Проверяем оба места: образы четырёх тактов должны дать в точности A₀ = {ЧИ, БС}, A₁ = {ЧЭ, БЛ}, A₂ = {ЧС, БИ}, A₃ = {ЧЛ, БЭ}, каждую пару один раз.</p>
    <p>Только тогда m(Fⱼ) = Aᵢ задаёт перестановку q(i) = j. Для всех четырёх i действует одна формула: <b>q(i) ≡ k + ε·i (mod 4)</b>. Фаза k = q(0) указывает место A₀. При обходе F с шагом +1 индекс A меняется на ε, поскольку ε² = 1. Остаток берём от 0 до 3.</p>
    <p>В столбце «Правые» единица соответствует процессу (ε = +1), ноль — результату (ε = −1). На 16 исходных моделях для каждого сочетания фазы и знака есть два типа. Совпадение пар не определяет размещение отдельных аспектов. Это проверка данной таблицы, не всех биекций.</p>
  </details>
  <p>Начинаем показ с A₀ для сравнения. Первый такт и временной порядок срабатывания формула не устанавливает.</p>`;
  const select = lab.querySelector('select');
  const buttons = [...lab.querySelectorAll('button')];
  function show(t) {
    const {name, bit, m, k, e, q} = t;
    select.value = name;
    for (const b of buttons) b.setAttribute('aria-pressed', b.hasAttribute('data-k') ? +b.dataset.k === k : +b.dataset.e === e);
    const order = indices.map(n => mod(k + n));
    const next = mod(e);
    const peer = models.find(u => u !== t && u.k === k && u.e === e);
    lab.querySelector('.answer').innerHTML = `<b>${name} · ${e === 1 ? 'процесс' : 'результат'}</b> («Правые»: ${bit}). После ЧИ и БС идёт пара ${pairs[next].replace(' ', ' и ')}. У ${peer.name} тот же цикл.
      <div class="route">${[...order,k].map(j => 'F' + sub[j]).join(' → ')}</div>
      <b>${[...order,k].map(j => 'A' + sub[q.indexOf(j)]).join(' → ')}</b>`;
    lab.querySelector('.steps').innerHTML = order.map(j => {
      const i = q.indexOf(j);
      return `<div data-j="${j}"><b>A${sub[i]} · ${pairs[i].replace(' ', ' · ')}</b>
        <div>F${sub[j]} {${j+1}, ${j+5}}</div><div>${j+1}: ${m[j]} · ${j+5}: ${m[j+4]}</div>
        <div>q(${i}) = ${j}</div><div class="route">F${sub[j]} → F${sub[mod(j+1)]}</div></div>`;
    }).join('');
    lab.querySelector('.calculation').innerHTML = `Фаза k = ${k}. Шаг ε ≡ q(1) − q(0) = ${q[1]} − ${k} ≡ ${e === 1 ? '+1' : '−1'} (mod 4).<br>Для ${name}: <b>q(i) ≡ ${k} ${e === 1 ? '+' : '−'} i (mod 4)</b>.`;
  }
  select.addEventListener('change', () => show(models[select.selectedIndex]));
  for (const b of buttons) b.addEventListener('click', () => {
    const t = models[select.selectedIndex];
    const k = Number(b.dataset.k ?? t.k), e = Number(b.dataset.e ?? t.e);
    if (k !== t.k || e !== t.e) show(models.find(u => u.k === k && u.e === e));
  });
  show(models.find(t => t.name === 'ЭИЭ'));
})();
