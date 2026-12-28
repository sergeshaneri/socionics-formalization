(() => {
 const root=document.getElementById('lab');
 if(!root) return;
 // Тип, строка H в табличных битах, аспекты по позициям (номера у ИЛЭ).
 const data=[["ИЛЭ", "1111111111111111", "12345678"], ["СЭИ", "1010101010101010", "56781234"], ["ЭСЭ", "1100110011001100", "65872143"], ["ЛИИ", "1001100110011001", "21436587"], ["ЭИЭ", "1111000011110000", "67852341"], ["ЛСИ", "1010010110100101", "23416785"], ["СЛЭ", "1100001111000011", "32147658"], ["ИЭИ", "1001011010010110", "76583214"], ["ЛИЭ", "1111111100000000", "87654321"], ["ЭСИ", "1010101001010101", "43218765"], ["СЭЭ", "1100110000110011", "34127856"], ["ИЛИ", "1001100101100110", "78563412"], ["ИЭЭ", "1111000000001111", "14325876"], ["СЛИ", "1010010101011010", "58761432"], ["ЛСЭ", "1100001100111100", "85674123"], ["ЭИИ", "1001011001101001", "41238567"]];
 const aspects='ЧИ БЛ ЧС БЭ БС ЧЭ БИ ЧЛ'.split(' ');
 const H=data.map(([,bits])=>Array.from(bits,b=>2*b-1));
 const P=data.map(([, ,m])=>aspects.map((_,i)=>m.indexOf(String(i+1))));
 const match=(rows,v)=>rows.findIndex(row=>row.every((n,i)=>n===v[i]));
 const opts=data.map(([n])=>`<option>${n}</option>`).join('');
 root.innerHTML=`<style>
 #lab{container-type:inline-size;background:#191426;border:1px solid #34294e;border-radius:14px;padding:clamp(10px,2vw,22px);margin:24px 0;font:400 18px/1.42 'Segoe UI',sans-serif;color:#f0eef5}
 #lab h3{font:400 22px/1.3 'Segoe UI',sans-serif;margin:0 0 10px;color:#c7a7ff}
 #lab p{margin:10px 0;font:inherit;color:inherit}
 #lab .tools{display:flex;gap:9px;flex-wrap:wrap;align-items:center}
 #lab select,#lab button{font:inherit;background:#100d1a;color:#f0eef5;border:1px solid #65518b;border-radius:8px;padding:6px 9px;min-height:44px}
 #lab button{color:#c7a7ff} #lab button:hover{border-color:#82dfec}
 #lab :focus-visible{outline:2px solid #82dfec;outline-offset:2px}
 #lab .blocks{display:flex;gap:12px;flex-wrap:wrap}
 #lab .grid{flex:1 1 340px;display:grid;grid-template-columns:60px repeat(8,minmax(0,1fr));gap:3px;align-items:center;font-size:17px;color:#c4bed4}
 #lab .grid span{text-align:center;padding:2px 0;white-space:nowrap}
 #lab .grid .pos,#lab .grid .neg{border-radius:4px;background:#203540;color:#82dfec;font-size:20px}
 #lab .grid .neg{background:#37284e;color:#d9c1ff}
 #lab .grid .prod{margin-top:5px;border-top:1px solid currentColor}
 #lab .model{border-top:1px solid #493961;padding-top:14px;margin-top:14px}
 #lab .answer{color:#82dfec} #lab .note{color:#c4bed4;font-size:17px;margin-bottom:0}
 </style><h3>Произведение двух строк H₁₆</h3>
 <div class="tools"><label>x <select aria-label="Строка x">${opts}</select></label><label>y <select aria-label="Строка y">${opts}</select></label><button type="button">Поменять x и y</button><button type="button">Взять y = x</button></div>
 <p>Столбцы 1–16: постоянный знак и 15 признаков. В таблице 1 означает +1, 0 означает −1. Перемножьте знаки по вертикали: одинаковые дают +, разные дают −.</p>
 <div class="blocks"></div><p role="status"></p>
 <div class="model"><h3>От типа к перестановке позиций</h3>
 <p>Для каждого типа t нужна модель А: биекция mₜ из позиций 1–8 в аспекты. Матрица H₁₆ её не задаёт. Перестановка πₜ = mₜ⁻¹ ∘ mИЛЭ находит у t позицию того же аспекта, что у ИЛЭ.</p>
 <div class="grid flow"></div><p class="result"></p></div>
 <p class="note">Источник: A0037, §§ 1–3; «markdown таблицы.md», строки 6–24 и 26–43.</p>`;
 const [a,b]=root.querySelectorAll('select'),[swap,same]=root.querySelectorAll('button');
 a.value='ИЭЭ'; b.value='ЛИЭ';
 function render(){
  const x=a.selectedIndex,y=b.selectedIndex;
  const v=H[x].map((n,i)=>n*H[y][i]), z=match(H,v), sum=v.reduce((s,n)=>s+n,0);
  const labels=[a.value,b.value,'×'];
  root.querySelector('.blocks').innerHTML=[0,8].map(k=>`<div class="grid">№${aspects.map((_,i)=>`<span>${k+i+1}</span>`).join('')}${[H[x],H[y],v].map((row,j)=>`<div>${labels[j]}</div>`+row.slice(k,k+8).map(n=>`<span class="${n>0?'pos':'neg'} ${j===2?'prod':''}">${n>0?'+':'−'}</span>`).join('')).join('')}</div>`).join('');
  const plus=v.filter(n=>n>0).length;
  root.querySelector('[role=status]').innerHTML=`Произведение (×) — строка <span class="answer">${data[z][0]}</span>. Скалярное произведение — сумма её элементов: ${plus} − ${16-plus} = ${sum}. ${sum?'Строки совпадают.':'Строки ортогональны.'}`;
  const comp=P[y].map(i=>P[x][i]), t=match(P,comp);
  const line=(name,arr)=>`<div>${name}</div>`+arr.map(n=>`<span>${n}</span>`).join('');
  root.querySelector('.flow').innerHTML=line('ИЛЭ',aspects)+line('i',aspects.map((_,i)=>i+1))+line('πᵧ(i)',P[y].map(i=>i+1))+line('πₓπᵧ',comp.map(i=>i+1));
  root.querySelector('.result').innerHTML=`Сначала πᵧ, затем πₓ. Для ЧИ: 1 → ${P[y][0]+1} → ${comp[0]+1}. По всем восьми позициям композиция даёт π типа <span class="answer">${data[t][0]}</span>. ${t===z?'Для этой пары метки совпали.':`Метка произведения строк другая: ${data[z][0]}.`} При смене порядка произведение строк сохраняется, а композиция может измениться.`;
 }
 a.onchange=b.onchange=render;
 swap.onclick=()=>{[a.value,b.value]=[b.value,a.value];render()};
 same.onclick=()=>{b.value=a.value;render()};
 render();
})();
