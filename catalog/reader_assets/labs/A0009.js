(() => {
  const lab = document.getElementById('lab');
  if (!lab) return;
  // A0009 §10: P sends a position in this model to its position in ИЛЭ.
  const types = [
    ['ИЛЭ', 0b0000, '12345678'],
    ['СЭИ', 0b1110, '56781234'],
    ['ЭСЭ', 0b0111, '65872143'],
    ['ЛИИ', 0b1001, '21436587'],
    ['ЭИЭ', 0b0011, '67852341'],
    ['ЛСИ', 0b1101, '23416785'],
    ['СЛЭ', 0b0100, '32147658'],
    ['ИЭИ', 0b1010, '76583214'],
    ['ЛИЭ', 0b0001, '87654321'],
    ['ЭСИ', 0b1111, '43218765'],
    ['СЭЭ', 0b0110, '34127856'],
    ['ИЛИ', 0b1000, '78563412'],
    ['ИЭЭ', 0b0010, '14325876'],
    ['СЛИ', 0b1100, '58761432'],
    ['ЛСЭ', 0b0101, '85674123'],
    ['ЭИИ', 0b1011, '41238567']
  ];
  const bits = a => a.toString(2).padStart(4, '0');
  const d = a => ((a >> 2) ^ (a >> 1)) & 1;
  const options = types.map(([name,a]) => `<option value="${a}">${name} · ${bits(a)}</option>`).join('');
  lab.innerHTML = `<style>
  #lab{padding:clamp(12px,2vw,22px);background:linear-gradient(135deg,#211a32,#14101f);border:1px solid #34294e;border-radius:14px;font:400 18px/1.45 "Segoe UI",sans-serif;color:#f0eef5}
  #lab h2{margin:0 0 12px;font:400 22px/1.3 "Segoe UI",sans-serif}
  #lab .pick,#lab .work{display:flex;flex-wrap:wrap;gap:12px;align-items:end}
  #lab label{flex:1 1 138px;color:#c4bed4}
  #lab select{display:block;width:100%;font:inherit;background:#100d1b;color:#f0eef5;border:1px solid #594975;border-radius:7px;min-height:44px;padding:4px}
  #lab button{flex:1 1 160px;color:#c7a7ff}
  #lab button:hover{background:#34294e}
  #lab .work{align-items:center;margin:16px 0;gap:18px}
  #lab .work>div{flex:1 1 280px;min-width:0}
  #lab .row{display:grid;grid-template-columns:5.2em repeat(4,1fr);gap:3px;margin:3px 0;align-items:center}
  #lab .map{grid-template-columns:3em repeat(8,1fr)}
  #lab .row span{text-align:center;background:#100d1b;border-radius:5px;padding:3px 0;font-variant-numeric:tabular-nums}
  #lab .row .flip{background:#23404e;color:#82dfec}
  #lab .head span{background:none;color:#c4bed4}
  #lab .result{color:#82dfec}
  #lab .note,#lab details{color:#c4bed4;font-size:17px;margin-top:10px}
  #lab summary{cursor:pointer;color:#c7a7ff;padding:8px 0}
  </style><h2>Как меняется переход при обмене типов</h2>
  <div class="pick"><label>Из типа y<select>${options}</select></label><label>В тип x<select>${options}</select></label><button type="button">Поменять местами</button></div>
  <div class="note">Код (e, n, l, q) отмечает единицами интроверсию, сенсорику, этику и рациональность. ИЛЭ = 0000. Складываем биты по модулю 2.</div>
  <div aria-live="polite"></div>
  <details><summary>Откуда берётся поправка</summary>
  Mₓ ставит позиции в соответствие аспект. Pₓ = M₀⁻¹ ∘ Mₓ переносит позицию в ИЛЭ. В произведении Pₓ ∘ Pᵧ сначала действует Pᵧ. К сумме кодов добавляется β(x,y)w, где w = 0110, а β(x,y) = q(x)d(y) — 2-коцикл на тройках (e,d,q) со значениями в F₂. Здесь d = n + l, у аристократов d = 1.
  <p>В переходе Rₓᵧ = Pₓ⁻¹ ∘ Pᵧ левый оператор обратный. Его код x + q(x)d(x)w. Поэтому коэффициент при w равен q(x)d(x) + q(x)d(y) = q(x)d(Δ).</p>
  <p>Только 16 моделей А. Источники: A0009, §§3–7, 10; «markdown таблицы.md», строки 4–24, 26–43.</p></details>`;
  const [from,to] = lab.querySelectorAll('select');
  const out = lab.querySelector('[aria-live]');
  const row = (label,values,style='',mask='') => `<div class="row ${style}">${label}${[...values].map((v,i) => `<span class="${mask[i]==='1'?'flip':''}">${v}</span>`).join('')}</div>`;
  function render() {
    const [X,x,px] = types[to.selectedIndex], [Y,y,py] = types[from.selectedIndex];
    const delta = x ^ y, q = x & 1, k = q * d(delta), mask = bits(k * 6);
    const r = delta ^ (k * 6);
    const [label,,predicted] = types.find(([,a]) => a === r);
    const direct = [...py].map(p => px.indexOf(p)+1).join('');
    const matches = [...direct].filter((p,i) => p === predicted[i]).length;
    out.innerHTML = `<div class="work"><div>
      ${row('Код','enlq','head')}${row('x',bits(x))}${row('y',bits(y))}
      ${row('Δ = x + y',bits(delta))}${row('+ '+k+'w',mask,'',mask)}${row('rₓᵧ',bits(r),'result',mask)}
      </div><div>q(x) · d(Δ) = ${q} · (${bits(delta)[1]} + ${bits(delta)[2]}) = ${k}
      <p class="result">${Y} → ${X}: ${bits(delta)} + ${mask} = ${bits(r)}</p>
      ${k?'Поправка меняет биты n и l.':'Код перехода совпадает с разностью.'} Метка оператора — ${label}.</div></div>
      ${row('Вход','12345678','map head')}${row('Pᵧ',py,'map')}${row('Rₓᵧ',direct,'map result')}${row('Pᵣ',predicted,'map result')}
      <div class="note">Читаем столбец сверху вниз: позиция в ${Y}, затем в ИЛЭ, затем в ${X} для того же аспекта. Последняя строка — перестановка по коду rₓᵧ. Совпадений с Rₓᵧ: ${matches} из 8.</div>`;
  }
  from.value = '4'; to.value = '1';
  from.onchange = to.onchange = render;
  lab.querySelector('button').onclick = () => {
    [from.value,to.value] = [to.value,from.value];
    render();
  };
  render();
})();
