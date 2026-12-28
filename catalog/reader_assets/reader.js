const filters = document.querySelector('#filters');
if (filters) {
  const input = filters.querySelector('input[type=search]');
  const topic = filters.querySelector('#topic');
  const labs = filters.querySelector('#labs-only');
  const normalize = s => s.toLowerCase().replaceAll('ё', 'е');
  const rows = Array.from(document.querySelectorAll('[data-id]'),
    row => [row, normalize(row.textContent)]);
  function search() {
    const terms = normalize(input.value.trim()).split(/\s+/);
    let found = 0;
    for (const [row, text] of rows) {
      row.hidden = (labs.checked && row.dataset.lab !== '1') ||
        (topic.value !== '' && !row.dataset.topics.split(' ').includes(topic.value)) ||
        !terms.every(term => text.includes(term));
      if (!row.hidden) found++;
    }
    document.querySelector('[role=status]').textContent = found ?
      `Показано: ${found} из ${rows.length}` : 'Ничего не найдено';
  }
  filters.hidden = false;
  filters.querySelector('button').onclick = () => {
    input.value = '';
    labs.checked = false;
    topic.value = '';
    search();
    input.focus();
  };
  input.oninput = search;
  topic.onchange = labs.onchange = search;
  window.addEventListener('pageshow', search);
}

const viewer = document.querySelector('dialog');
if (viewer?.showModal) {
  const canvas = viewer.querySelector('.canvas');
  const [less, actual, more, fit, close] = viewer.querySelectorAll('button');
  let image;
  function resize(width) {
    const x = (canvas.scrollLeft + canvas.clientWidth / 2) / canvas.scrollWidth;
    const y = (canvas.scrollTop + canvas.clientHeight / 2) / canvas.scrollHeight;
    image.style.width = width;
    canvas.scrollLeft = x * canvas.scrollWidth - canvas.clientWidth / 2;
    canvas.scrollTop = y * canvas.scrollHeight - canvas.clientHeight / 2;
  }
  less.onclick = () => resize(Math.max(160, image.width / 1.4) + 'px');
  more.onclick = () => resize(Math.min(4800, image.width * 1.4) + 'px');
  actual.onclick = () => resize('auto');
  fit.onclick = () => resize('100%');
  close.onclick = () => viewer.close();
  for (const link of document.querySelectorAll('.expand')) {
    link.onclick = event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      image = link.querySelector('img').cloneNode();
      canvas.replaceChildren(image);
      viewer.showModal();
      canvas.scrollTo(0, 0);
      event.preventDefault();
    };
  }
}

