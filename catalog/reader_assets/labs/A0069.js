(() => {
  'use strict';
  const lab = document.getElementById('lab');
  if (!lab) return;
  // A0069, §§ 1–3. Each digit is the image of a position, in order 1…8.
  const generators = {r: '23416785', s: '14325876', t: '56781234'};
  const apply = (p, g) => generators[g][p[0]-1] + generators[g][p[1]-1];
  const pair = p => `(${p[0]}, ${p[1]})`;
  const distance = p => Math.min(Math.abs(p[0]-p[1]) % 4, 4 - Math.abs(p[0]-p[1]) % 4);
  const across = p => (p[0] > 4) !== (p[1] > 4);
  const relation = p => (across(p) ? ['V','AV','OV'] : ['I','A','O'])[distance(p)];

  function paths(start) {
    const words = new Map([[start, '']]);
    // Map iteration visits newly inserted pairs in breadth-first order.
    for (const [p, word] of words) {
      for (const g of Object.keys(generators)) {
        const next = apply(p, g);
        if (!words.has(next)) words.set(next, word + g);
      }
    }
    return words;
  }

  lab.innerHTML = `<style>
    #lab {container-type:inline-size; margin:1.5rem 0; padding:clamp(7px,1.6vw,16px); border:1px solid #34294e; border-radius:14px; background:linear-gradient(145deg,#211a32,#13101e); box-shadow:inset 0 1px #392e50,0 8px 24px #08061055; color:#f0eef5; font:18px/1.45 'Segoe UI',sans-serif}
    #lab h2 {margin:0 0 6px; font:600 22px/1.3 'Segoe UI',sans-serif; color:#c7a7ff}
    #lab .layout {display:grid; gap:18px; margin:12px 0; align-items:start}
    #lab .matrix {display:grid; grid-template-columns:.7fr repeat(8,minmax(0,1fr)); gap:3px; align-items:center; text-align:center; color:#c4bed4; width:100%; max-width:440px; margin:auto}
    #lab button {min-width:0; padding:4px 8px; font:inherit; color:#f0eef5; background:#191426; border:1px solid #594975; border-radius:6px; cursor:pointer}
    #lab .matrix button {padding:0; min-height:38px; aspect-ratio:1; width:100%; white-space:nowrap; color:#c4bed4; border-color:#403457; background:#100d1b}
    #lab .matrix .orbit {border-color:#c7a7ff; background:#453061; color:white}
    #lab .matrix [aria-pressed=true] {background:#c7a7ff; color:#0b0912; font-weight:600}
    #lab .matrix .current {box-shadow:inset 0 0 0 2px #82dfec; border-color:#0b0912}
    #lab button:hover {border-color:#fff}
    #lab button:focus-visible {outline:3px solid white; outline-offset:0; z-index:1}
    #lab .actions {display:flex; flex-wrap:wrap; gap:6px; margin:10px 0}
    #lab [data-gen] {flex:1; color:#82dfec; font-weight:600}
    #lab .result {font-weight:600; color:#c7a7ff; font-size:21px}
    #lab .step {background:#0b0912; border-radius:10px; padding:10px; color:#82dfec; margin-bottom:10px}
    #lab .note {color:#c4bed4}
    #lab details {border-top:1px solid #34294e; padding-top:10px}
    #lab summary {cursor:pointer; color:#c7a7ff}
    #lab .routes {display:flex; flex-wrap:wrap; gap:6px; margin-top:10px}
    @container (min-width:710px) {#lab .layout {grid-template-columns:1.1fr 1fr}}
    @container (max-width:365px) {#lab .matrix {gap:2px} #lab .matrix button {font-size:clamp(14px,5.15cqi,18px)}}
  </style>
  <h2>Как получить орбиту пары?</h2>
  <div>Выберите клетку: строка задаёт x, столбец — y. С клавиатуры — стрелки и Enter.</div>
  <div class="layout">
    <div><div class="matrix" role="group" aria-label="Упорядоченные пары позиций"></div>
    <div class="note">Светлая клетка — начало, фиолетовые — вся орбита. Бирюзовая рамка отмечает текущую пару.</div></div>
    <div><div aria-live="polite" aria-atomic="true"><div class="result"></div><div class="why"></div></div>
    <div class="actions"><button type="button" data-gen="r" aria-label="r — поворот">r</button><button type="button" data-gen="s" aria-label="s — отражение">s</button><button type="button" data-gen="t" aria-label="t — обмен слоями">t</button><button type="button" class="reset">К началу</button></div>
    <div class="step" aria-live="polite"></div>
    <div>На каждом шаге одна перестановка действует на обе позиции:</div>
    <div>r — поворот на шаг по циклам (1 2 3 4) и (5 6 7 8);</div>
    <div>s — отражение: 2 ↔ 4, 6 ↔ 8;</div>
    <div>t — обмен слоями: 1 ↔ 5, 2 ↔ 6, 3 ↔ 7, 4 ↔ 8.</div></div>
  </div>
  <details><summary>Как дойти до каждой пары?</summary>
  К каждой новой паре применяем r, s и t. Когда новых пар нет, орбита полна: обратный поворот дают три поворота, а s и t обратны сами себе. Выберите цель, чтобы увидеть кратчайший путь от начала.
  <div class="routes"></div></details>`;
  const find = selector => lab.querySelector(selector);
  const matrix = find('.matrix');
  const cells = new Map();
  let start, current, words, count;
  for (let x = 0; x <= 8; x++) {
    for (let y = 0; y <= 8; y++) {
      if (!x || !y) {
        const label = document.createElement('span');
        label.textContent = x || y || '↘';
        matrix.append(label);
        continue;
      }
      const p = `${x}${y}`;
      const cell = document.createElement('button');
      cell.type = 'button';
      cell.dataset.pair = p;
      cell.textContent = relation(p);
      cell.onclick = () => choose(p);
      cell.onkeydown = event => {
        const next = {ArrowLeft:[x,y-1], ArrowRight:[x,y+1], ArrowUp:[x-1,y], ArrowDown:[x+1,y]}[event.key];
        if (!next) return;
        event.preventDefault();
        const target = cells.get(next.join(''));
        if (target) {
          cell.tabIndex = -1;
          target.tabIndex = 0;
          target.focus();
        }
      };
      cells.set(p, cell);
      matrix.append(cell);
    }
  }

  function show(p, text) {
    cells.get(current)?.classList.remove('current');
    current = p;
    cells.get(p).classList.add('current');
    find('.step').textContent = text;
  }

  function choose(p) {
    start = p;
    words = paths(p);
    count = 0;
    for (const [key, cell] of cells) {
      cell.tabIndex = key === p ? 0 : -1;
      cell.setAttribute('aria-pressed', String(key === p));
      cell.classList.toggle('orbit', words.has(key));
      cell.setAttribute('aria-label', `Пара ${pair(key)}, ${relation(key)}${words.has(key) ? ', в орбите' : ''}`);
    }
    find('.result').textContent = `${pair(p)} · ${relation(p)} · ${words.size} пар`;
    const d = distance(p);
    find('.why').textContent = `Слои ${across(p) ? 'разные' : 'совпадают'}. Расстояние по кругу из четырёх мест: ${d}. Оба признака сохраняются. Для каждой из 8 первых позиций ${d === 1 ? 'есть два соседа на выбор' : 'вторая позиция определена однозначно'}.`;
    show(p, `Начало: ${pair(p)}. Выберите r, s или t.`);
    const routes = find('.routes');
    routes.replaceChildren();
    for (const [goal, word] of words) {
      const button = document.createElement('button');
      button.type = 'button';
      button.textContent = pair(goal);
      button.onclick = () => {
        let q = start, route = pair(q);
        for (const g of word) {
          q = apply(q, g);
          route += ` → ${g} → ${pair(q)}`;
        }
        count = word.length;
        show(q, `От начала: ${route}`);
      };
      routes.append(button);
    }
  }
  for (const button of lab.querySelectorAll('[data-gen]')) {
    button.onclick = () => {
      const g = button.dataset.gen;
      const next = apply(current, g);
      show(next, `Шаг ${++count} · ${g}: ${pair(current)} → ${pair(next)}. ${next === current ? 'Обе позиции остались на месте.' : `x: ${current[0]} → ${next[0]}, y: ${current[1]} → ${next[1]}.`}`);
    };
  }
  find('.reset').onclick = () => choose(start);
  choose('16');
})();
