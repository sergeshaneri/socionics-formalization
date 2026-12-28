"""Flat, offline edition. Only the supplied output directory is generated."""
from html import escape as esc
from pathlib import Path
import re

ASSETS = Path(__file__).with_name('reader_assets')


def _card(key):
    return f'../artifacts/{key}/card.md'


def _row(item):
    key, preview = item['id'], item['preview']
    href = f'{key}.html'
    original = esc(item['title'])
    title = esc(preview['title']) if preview else original
    note = original if title != original else ''
    topics = esc(' · '.join(item.get('labels', item['topics'])))
    codes = esc(' '.join(item['topics']))
    lab = bool(preview and (ASSETS / 'labs' / (key + '.js')).is_file())
    kind = esc(item['kind'])
    status = f'Рисунки: {len(preview["figures"])}' if preview else 'Без иллюстраций'
    if lab:
        status += '<span class="lab-note">Интерактив</span>'
    return f"""<li data-id="{key}" data-lab="{int(lab)}" data-topics="{codes}"><a href="{href}">
    <span class="number">{key}</span><span>{title}<small>{note}</small>
    <small>{topics}</small></span><small>{status}</small></a>
    <span hidden>{kind} {codes}</span></li>"""


def _index(entries):
    rows = ''.join(map(_row, entries))
    themes = {code: label for e in entries for code, label in zip(e['topics'], e.get('labels', e['topics']))}
    options = ''.join(f'<option value="{esc(code)}">{esc(label)}</option>'
                      for code, label in sorted(themes.items(), key=lambda pair: pair[1]))
    return f"""<h1>Каталог исследований</h1>
    <div hidden id="filters" role="search">
    <input type="search" aria-label="Поиск по каталогу" placeholder="Название или ID">
    <select id="topic" aria-label="Тема"><option value="">Все темы</option>{options}</select>
    <label><input id="labs-only" type="checkbox"> С интерактивом</label>
    <button>Сбросить</button></div>
    <p role="status">Всего: {len(entries)}</p><ul>{rows}</ul>"""


def build(out: Path, entries: list[dict]) -> None:
    css = (ASSETS / 'reader.css').read_text(encoding='utf8')
    js = (ASSETS / 'reader.js').read_text(encoding='utf8')
    seen = set()
    for item in entries:
        key = item['id']
        if not re.fullmatch(r'A[0-9]+', key) or key in seen:
            raise ValueError(f'Invalid or duplicate ID: {key}')
        seen.add(key)
        for file in item['files']:
            href = file['href']
            if not href or href.startswith('/') or re.search(r'[\\:\x00-\x1f]|^\s', href):
                raise ValueError(f'Expected a local relative URL for {key}')
    out.mkdir(parents=True, exist_ok=True)

    def write(name, title, content, experiment=''):
        if re.search(r'</script', experiment, re.I):
            raise ValueError(f'Unexpected closing script tag: {name}')
        supplement = f'<script>{experiment}</script>' if experiment else ''
        english = f'<a href="../reader-en/{name}.html" lang="en" hreflang="en">EN · English</a>' if (out.parent / 'reader-en' / f'{name}.html').is_file() else ''
        html = f"""<!doctype html>
<html lang="ru"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)} · Obsidian Violet</title><style>{css}</style></head>
<body><header><a href="index.html">Формальная соционика</a>
<a href="../previews/REGISTER.md">Реестр · MD</a>{english}</header>
<main>{content}</main><script>{js}</script>{supplement}</body></html>
"""
        (out / f'{name}.html').write_text(html, encoding='utf8', newline='\n')

    write('index', 'Каталог исследований', _index(entries))
    articles = [item for item in entries if item['preview']]
    names = {'index.html'}
    for pos, item in enumerate(articles):
        key = item['id']
        script = ASSETS / 'labs' / (key + '.js')
        experiment = script.read_text(encoding='utf8') if script.is_file() else ''
        write(key, item['preview']['title'], _article(articles, pos, bool(experiment)), experiment)
        names.add(key + '.html')
    for item in entries:
        if item['preview'] is None:
            key = item['id']
            write(key, item['title'], _pending(item))
            names.add(key + '.html')
    for old in out.glob('*.html'):
        if old.name not in names and old.is_file():
            old.unlink()


def _figure(key, number, fig):
    url = f'../previews/{key}/figure-{number}.svg'
    return f"""<figure>
    <h2><span class="number">Рис. {number}</span> {esc(fig['title'])}</h2>
    <a class="expand" href="{url}"><img src="{url}" alt="{esc(fig['alt'])}">
    <span>Открыть в полном размере</span></a>
    <figcaption>{esc(fig['caption'])}<small>Источник: {esc(fig['source'])}</small></figcaption>
    </figure>"""


def _file(file):
    download = ' download' if file['download'] else ''
    label = ('Скачать: ' if download else '') + esc(file['label'])
    return f'<a href="{esc(file["href"])}"{download}>{label}</a>'


def _article(articles, pos, interactive=False):
    item = articles[pos]
    key, preview = item['id'], item['preview']
    panels = [_figure(key, n, fig) for n, fig in enumerate(preview['figures'], 1)]
    if interactive:
        panels.insert(1, '<section id="lab"></section>')
    figures = ''.join(panels)
    fields = [('method', 'Метод'), ('result', 'Результат'), ('limits', 'Границы вывода')]
    text = ''.join(f'<h2>{label}</h2><p>{esc(preview[field])}</p>'
                   for field, label in fields if preview.get(field))
    links = ''.join(map(_file, item['files']))
    audit = ''.join(f'<p>{esc(preview[field])}</p>' for field in ('reading', 'check') if preview.get(field))
    if preview.get('open'):
        text += '<h2>Открытые вопросы</h2><p>' + esc(preview['open']) + '</p>'
    if audit:
        text += '<details class="audit"><summary>Источники и объём проверки</summary>' + audit + '</details>'
    jumps = '<a href="#materials">Материалы</a>'
    if interactive:
        jumps += '<span class="lab-jump"> · <a href="#lab">Интерактив</a></span>'
    nav = ['<a href="index.html">Каталог</a>']
    if pos:
        prev = articles[pos - 1]['id']
        nav.insert(0, f'<a rel="prev" href="{prev}.html">← {prev}</a>')
    if pos + 1 < len(articles):
        nxt = articles[pos + 1]['id']
        nav.append(f'<a rel="next" href="{nxt}.html">{nxt} →</a>')
    return f"""<article>
    <nav aria-label="Исследования">{''.join(nav)}</nav>
    <div class="jumps"><span class="number">{key}</span> · {jumps}</div>
    <h1>{esc(preview['title'])}</h1><p>{esc(preview['lead'])}</p>
    {figures}{text}
    <footer id="materials"><h2>Материалы</h2>{esc(item['title'])}
    <a href="{_card(key)}">Исходная карточка · MD</a>{links}</footer>
    <nav aria-label="Продолжить чтение">{''.join(nav)}</nav></article>
    <dialog aria-label="Просмотр рисунка">
    <div class="tools"><button aria-label="Уменьшить">−</button><button>100%</button>
    <button aria-label="Увеличить">+</button><button>По ширине</button>
    <button autofocus>Закрыть</button></div>
    <div class="canvas" tabindex="0"></div></dialog>"""





def _pending(item):
    key = item['id']
    summary = esc(item.get('summary', ''))
    results = ''.join('<li>' + esc(r['text']) + '<small>' + esc(r.get('basis', '')) + '</small></li>' for r in item.get('reported_results', []))
    limits = ''.join('<li>' + esc(r) + '</li>' for r in item.get('limitations', []))
    links = ''.join(map(_file, item['files']))
    return f'<article><nav><a href="index.html">Каталог</a></nav><span class="number">{key}</span><h1>{esc(item["title"])}</h1><p>Иллюстрации не подготовлены. Материал ожидает содержательной проверки.</p><p>{summary}</p><h2>Заявленные результаты</h2><ul>{results}</ul><h2>Ограничения</h2><ul>{limits}</ul><footer id="materials"><h2>Материалы</h2><a href="{_card(key)}">Исходная карточка · MD</a>{links}</footer></article>'
