(() => {
  const lab = document.getElementById('lab');
  if (!lab) return;
  const rows = ['3 7 ', ' 4 8', '5 1 ', ' 6 2'];
  const at = (x,y) => rows[y%4][x%4];
  lab.innerHTML = `<style>
#lab{background:linear-gradient(125deg,#191426,#100d1b);border:1px solid #34294e;border-radius:14px;padding:clamp(10px,2vw,24px);margin:24px 0;font:400 18px/1.45 'Segoe UI',sans-serif;color:#c4bed4}
#lab .layout{display:flex;align-items:center;flex-wrap:wrap;gap:16px}
#lab .board{display:grid;grid-template:repeat(6,1fr)/repeat(6,1fr);position:relative;flex:1 1 305px;max-width:420px;aspect-ratio:1;place-items:center;margin:auto;color:#c4bed4}
#lab .info{flex:1 1 285px;min-width:0}
#lab svg{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}
#lab button{display:grid;place-items:center;position:relative;font:inherit;color:#f0eef5;padding:0;border:1px solid #776495;background:#211932;cursor:pointer;border-radius:50%;width:42px;height:42px}
#lab button:hover{border-color:#fff}
#lab button:focus-visible{outline:3px solid white;outline-offset:2px}
#lab button[aria-pressed=true]{background:#c7a7ff;color:#100d1b}
#lab .target{border:2px solid #82dfec;color:#82dfec}
#lab .step{width:auto;border-radius:10px;padding:0 16px;height:46px;color:#82dfec;margin:12px 0}
#lab .result{font-size:22px;color:#f0eef5;margin:10px 0 4px}
#lab .sum{color:#82dfec;font-variant-numeric:tabular-nums}
#lab .note{border-top:1px solid #34294e;margin-top:15px;padding-top:12px;font-size:17px}
#lab [role=status]{font:inherit}
#lab .title{color:#c7a7ff;font-size:21px;text-wrap:balance}
</style><div class="title">Передача контроля · шаг a = (1, 1)</div>
<div class="layout"><div class="board" role="group" aria-label="Позиции модели А на квадрате периода 4">
<svg viewBox="0 0 6 6" aria-hidden="true" fill="none" stroke-width=".03">
<path d="M1.5 1.5h4M1.5 5.5h4" stroke="#c7a7ff"/><path d="M1.5 1.5v4M5.5 1.5v4" stroke="#82dfec"/>
<g stroke="#82dfec" stroke-width=".055"><path d="M0 0L1 1"/><path d="M.39 .65H.65V.39"/></g></svg></div>
<div class="info">Выберите номер позиции. Стрелка ведёт на одну клетку вправо и вниз. Голубой ободок отмечает все копии цели.
<div role="status" aria-atomic="true"></div><button type="button" class="step">Сделать шаг ↘</button>
<div class="cycle"></div></div></div>
<div class="note">В реконструкции диаграммы Джойнтона позиции занимают узлы H с чётной суммой x + y в ℤ₄². Шаг прибавляет 2 к сумме до склейки и сохраняет чётность. Таблица ИТО задаёт образы только на H. Продолжение на нечётные узлы и непрерывные цветовые поля не единственно. Источник: A0093, §§ 0, 3–4, 23, 25–26.</div>`;
  const board = lab.querySelector('.board');
  const nodes = [];
  function cell(tag,text,x,y) {
    const el = document.createElement(tag);
    el.textContent = text;
    el.style.gridArea = `${y+2} / ${x+2}`;
    board.append(el);
    return el;
  }
  cell('span','y↓',-1,-1);
  for (let i=0;i<=4;i++) {
    cell('span',i===4?'4 x':i,i,-1);
    cell('span',i,-1,i);
  }
  for (let y=0;y<=4;y++) for (let x=y%2;x<=4;x+=2) {
    const n = at(x,y), b = cell('button',n,x,y);
    b.type='button'; b.dataset.n=n; b.dataset.xy=[x,y].join(',');
    b.setAttribute('aria-label',`Позиция ${n}, x ${x}, y ${y}`);
    b.onclick=()=>show(x%4,y%4);
    nodes.push(b);
  }
  function show(x,y) {
    const u=x+1,v=y+1, next=at(u,v);
    for (const b of nodes) {
      b.setAttribute('aria-pressed',String(b.dataset.n===at(x,y)));
      b.classList.toggle('target',b.dataset.n===next);
    }
    board.querySelector('g').setAttribute('transform',`translate(${x+1.5} ${y+1.5})`);
    const seam = u===4 && v===4 ? 'Все четыре угла — один узел.' : u===4 ? 'Правый край совпадает с левым.' : v===4 ? 'Нижний край совпадает с верхним.' : 'Шаг внутри квадрата.';
    lab.querySelector('[role=status]').innerHTML=`<div class="result">${at(x,y)} → ${next}</div><div class="sum">(${x}, ${y}) + (1, 1) = (${u}, ${v})<br>≡ (${u%4}, ${v%4}) по модулю 4</div>${seam}`;
    lab.querySelector('.cycle').textContent='Обход: '+Array.from({length:5},(_,k)=>at(x+k,y+k)).join(' → ');
    lab.querySelector('.step').onclick=()=>show(u%4,v%4);
  }
  show(3,1);
})();