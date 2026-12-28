(() => {
  'use strict';
  const lab = document.getElementById('lab');
  if (!lab) return;
  const forms = ['e', 'n', 'e + n'];
  const cells = Array.from({length: 16}, (_, i) => {
    const row = Math.floor(i / 4), col = i % 4;
    const e = row % 2, n = col % 2;
    return {row, col, e, n, values: [e, n, (e + n) % 2],
      corner: `${e ? 'сверху' : 'снизу'} ${n ? 'слева' : 'справа'}`};
  });
  let mode = 2, selected = 1;
  lab.setAttribute('aria-label', 'Бинаризации плиток Каллинейна');
  lab.innerHTML = `<style>
    #lab {container-type:inline-size; padding:clamp(12px,3vw,24px); color:#f0eef5; background:linear-gradient(130deg,#191426,#0b0912); border:1px solid #34294e; border-radius:12px; font:18px/1.45 'Segoe UI',sans-serif}
    #lab h2 {font:600 22px/1.3 'Segoe UI',sans-serif; margin:0 0 8px}
    #lab .modes {display:flex; gap:8px; margin:16px auto; max-width:380px}
    #lab .modes button {flex:1; padding:4px; color:#f0eef5; border-radius:10px}
    #lab .modes [aria-pressed=true] {background:#c7a7ff; color:#0b0912; font-weight:700}
    #lab button:focus-visible {outline:3px solid #fff; outline-offset:2px; z-index:2; position:relative}
    #lab .boards {display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:24px; max-width:560px; margin:auto; text-align:center}
    #lab .board {display:grid; grid-template-columns:repeat(4,1fr); margin:8px auto 0; max-width:264px}
    #lab .tile, #lab .bit {display:grid; place-items:center; aspect-ratio:1; width:100%; box-sizing:border-box; padding:0; min-width:0; min-height:0; border-radius:0; border:1px solid #0b0912}
    #lab .tile {background:linear-gradient(to var(--corner),#34294e 49.5%,#c7a7ff 50.5%)}
    #lab .bit {background:#0b0912; color:#f0eef5; border-color:#34294e; font-weight:600}
    #lab .one {background:#82dfec; color:#0b0912}
    #lab .tile[aria-pressed=true], #lab .bit[aria-current=true] {box-shadow:inset 0 0 0 2px #0b0912,inset 0 0 0 5px #fff,inset 0 0 0 7px #0b0912}
    #lab .tile:hover {filter:brightness(1.2)}
    #lab .check {margin:18px 0 12px; padding:12px; background:#191426; border-left:3px solid #82dfec}
    #lab output {display:block; color:#82dfec; font-weight:600; font-size:20px}
    #lab details {margin-top:12px; color:#c4bed4}
    #lab summary {cursor:pointer; color:#c7a7ff; padding:9px 0}
    @container (max-width:429px) {
      #lab .boards {grid-template-columns:1fr; gap:12px}
      #lab .board {max-width:192px}
    }
  </style>
  <h2>Какой бит получит плитка?</h2>
  <p>Выберите правило и плитку. Белая рамка отмечает одну и ту же клетку на обоих рисунках.</p>
  <div class="modes" role="group" aria-label="Правило бинаризации">${forms.map(f => `<button type="button">${f}</button>`).join('')}</div>
  <div class="boards">
    <div>Плитки<div class="board" role="group" aria-label="Выбор плитки со стрелками или нажатием">${cells.map(({e,n,row,col,corner}) =>
      `<button type="button" class="tile" aria-label="Строка ${row+1}, столбец ${col+1}, угол ${corner}" style="--corner:${e?'top':'bottom'} ${n?'left':'right'}"></button>`).join('')}</div></div>
    <div><span class="pattern"></span><div class="board">${'<span class="bit"></span>'.repeat(16)}</div></div>
  </div>
  <div class="check" aria-live="polite" aria-atomic="true"><span></span><output></output></div>
  <p class="pairs"></p>
  <details><summary>Почему правил три?</summary>
    <p>В этой реконструкции прямой угол лавандового треугольника задаёт код en. Снизу e = 0, сверху e = 1; справа n = 0, слева n = 1.</p>
    <p>У кода 00 три возможных партнёра в паре с результатом 0. Два оставшихся кода дают 1. Это три ненулевые линейные формы на двух битах. Сумма по модулю 2 равна 1 только при разных битах, поэтому третья маска не добавляет классов.</p>
    <p>Здесь проверяется одна раскладка из четырёх ромбов. Это не доказательство теоремы Каллинейна о симметрии при перестановках и не вывод о свойствах типов (A0178, §§ 2, 7).</p>
  </details>`;

  const tiles = [...lab.querySelectorAll('.tile')];
  const bits = lab.querySelectorAll('.bit');
  const buttons = lab.querySelectorAll('.modes button');
  function render() {
    buttons.forEach((b,k) => b.setAttribute('aria-pressed', k === mode));
    lab.querySelector('.pattern').textContent = ['Строки','Столбцы','Шахматный узор'][mode];
    tiles.forEach((tile,i) => {
      const value = cells[i].values[mode];
      tile.tabIndex = i === selected ? 0 : -1;
      tile.setAttribute('aria-pressed', i === selected);
      bits[i].textContent = value;
      bits[i].classList.toggle('one', value === 1);
      bits[i].setAttribute('aria-current', i === selected);
    });
    const {row,col,e,n,corner,values} = cells[selected];
    lab.querySelector('.check span').textContent = `Строка ${row+1}, столбец ${col+1}. Угол ${corner}: e = ${e}, n = ${n}.`;
    lab.querySelector('output').textContent = mode === 2 ? `(${e} + ${n}) mod 2 = ${values[2]}` : `${forms[mode]} = ${values[mode]}`;
    const pair = v => cells.filter(c => c.row < 2 && c.col < 2 && c.values[mode] === v).map(c => `${c.e}${c.n}`).join(' и ');
    lab.querySelector('.pairs').textContent = `Коды ${pair(0)} дают 0, а ${pair(1)} дают 1. Каждый код встречается четыре раза: восемь нулей и восемь единиц.`;
  }
  buttons.forEach((button,k) => button.onclick = () => { mode = k; render(); });
  tiles.forEach((tile,i) => {
    tile.onclick = () => { selected = i; render(); };
    tile.onkeydown = event => {
      const {row,col} = cells[i];
      const step = {ArrowLeft:col && -1, ArrowRight:col < 3 && 1,
        ArrowUp:row && -4, ArrowDown:row < 3 && 4}[event.key];
      if (step === undefined) return;
      event.preventDefault();
      if (step) {
        selected = i + step;
        render();
        tiles[selected].focus();
      }
    };
  });
  render();
})();
