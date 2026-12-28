"""Editorial illustrations are separate from the scientific corpus and its manifests."""
from __future__ import annotations

from hashlib import sha256
from importlib import import_module
import json
from pathlib import Path, PurePosixPath
import re
from urllib.parse import quote
from xml.etree import ElementTree as ET

RENDERERS = {'matrix': 'violet_grid', 'bars': 'violet_plot', 'table': 'violet_table',
             'cycle': 'violet_graph', 'permutation': 'violet_graph'}


def module(name):
    return import_module('.' + name, __package__) if __package__ else import_module(name)


def fields(obj, names):
    for key in names.split():
        if not isinstance(obj.get(key), str) or not obj[key].strip():
            raise ValueError('Missing or empty field: ' + key)


def check_svg(text):
    if re.search(r'<!DOCTYPE|<!ENTITY|<\?xml-stylesheet|@import|url\(\s*[^#\s]', text, re.I):
        raise ValueError('External resources are not allowed in preview SVG')
    root = ET.fromstring(text)
    if root.tag != '{http://www.w3.org/2000/svg}svg' or not root.get('viewBox'):
        raise ValueError('SVG namespace or viewBox missing')
    for node in root.iter():
        if node.tag.split('}')[-1].lower() in ('script', 'foreignobject', 'iframe', 'image', 'object'):
            raise ValueError(f'Not a static diagram: {node.tag}')
        for name, value in node.attrib.items():
            name = name.split('}')[-1].lower()
            if name.startswith('on') or (name in ('href', 'src') and not value.startswith('#')):
                raise ValueError('Unsafe SVG attribute: ' + name)


def render(folder, number, figure):
    fields(figure, 'title kind alt caption source')
    path = folder / f'figure-{number}.svg'
    kind = figure['kind']
    if kind == 'custom':
        text = path.read_text(encoding='utf-8-sig')
    else:
        if kind not in RENDERERS:
            raise ValueError(f'Unknown illustration kind: {kind}')
        text = module(RENDERERS[kind]).render(figure)
    check_svg(text)
    return path, text if kind != 'custom' else None


def load(folder):
    path = folder / 'content.json'
    if not path.is_file():
        return None
    data = json.loads(path.read_text(encoding='utf-8-sig'))
    if data.get('id') != folder.name:
        raise ValueError('ID and folder disagree')
    fields(data, 'title lead method result limits reading check')
    if not isinstance(data.get('open'), str):
        raise ValueError('Missing open question field')
    if not isinstance(data.get('figures'), list) or not data['figures']:
        raise ValueError('No illustrations')
    prepared = dict(render(folder, n, f) for n, f in enumerate(data['figures'], 1))
    if set(folder.glob('figure-*.svg')) - prepared.keys():
        raise ValueError('Stale figure files')
    for target, text in prepared.items():
        if text is not None:
            target.write_text(text, encoding='utf-8', newline='\n')
    return data


def sources(record, index):
    """Keep uncertain links in the original relations section only."""
    found = {}
    companions = [index[r['id']] for r in record.get('relations', [])
                  if r['type'] in {'accompanies', 'contains_report_copy', 'is_representation_of'}]
    for owner in [record, *companions]:
        paths = list(owner.get('read_first', []))
        for key in ['source_files', 'representations']:
            paths.extend(item['path'] for item in owner.get(key, []))
        for name in paths:
            path = PurePosixPath(name)
            if path.is_absolute() or '..' in path.parts or '\\' in name:
                raise ValueError(f'Invalid source path: {name}')
            suffix = path.suffix.lower()
            if owner != record and suffix not in {'.zip', '.md', '.pdf'}:
                continue
            label = {'.zip': 'Архив', '.md': 'Текст', '.pdf': 'PDF'}.get(suffix, 'Материалы')
            if owner.get('kind') == 'damaged_archive':
                label = 'Повреждённый архив'
            if len(paths) != 1 and suffix != '.zip':
                label = path.name
            if owner != record:
                label += ' · ' + owner['id']
            found.setdefault(name, dict(label=label, href='../../' + quote(name, safe='/.-_'),
                                        download=suffix == '.zip'))
    links = list(found.values())
    if record['id'] in ('A0170', 'A0189'):
        links.append(dict(label='Сверка числовых условий на 16 моделях',
                          href='../previews/evidence/README.md', download=False))
    return links


def prepare(catalog: Path, records: list[dict]) -> list[dict]:
    index = {r['id']: r for r in records}
    folder = catalog / 'previews'
    unknown = {p.parent.name for p in folder.glob('*/content.json')} - set(index)
    if unknown:
        raise ValueError(f'Unexpected preview IDs: {sorted(unknown)}')
    entries = []
    for record in records:
        key = record['id']
        if not re.fullmatch('A[0-9]{4}', key):
            raise ValueError(f'Invalid ID: {key}')
        try:
            preview = load(folder / key)
        except Exception as exc:
            raise ValueError(f'{key}: {exc}') from exc
        entries.append(dict(id=key, title=record['title'], topics=record.get('topics', []),
                            kind=record['kind'], preview=preview, files=sources(record, index),
                            summary=record.get('summary', ''), reported_results=record.get('reported_results', []),
                            limitations=record.get('limitations', []), review_status=record.get('review_status', '')))
    return entries


def md(value):
    return re.sub(r'([\\`*_\[\]<>|$])', r'\\\1', value.replace('\n', ' '))


def markdown(entry):
    data, key = entry['preview'], entry['id']
    if not data:
        return ''
    links = [f'[Читать с иллюстрациями](../../reader/{key}.html)']
    links.extend(f"[{md(item['label'])}](<../{item['href']}>)" for item in entry['files'])
    parts = [' · '.join(links), '## ' + md(data['title']), md(data['lead']), md(data['method'])]
    for n, fig in enumerate(data['figures'], 1):
        src = f'../../previews/{key}/figure-{n}.svg'
        parts.extend(['### ' + md(fig['title']), f"![{md(fig['alt'])}]({src})", md(fig['caption']),
                      f"[Открыть SVG]({src}) · Источник: {md(fig['source'])}"])
    parts.extend(['**Результат.** ' + md(data['result']), '**Границы вывода.** ' + md(data['limits']), '---'])
    return '\n\n'.join(parts)


def fingerprint(folder, data):
    h = sha256(json.dumps(data, ensure_ascii=False, sort_keys=True).encode('utf-8'))
    for n in range(1, len(data['figures']) + 1):
        h.update((folder / f'figure-{n}.svg').read_text(encoding='utf-8-sig').encode('utf-8'))
    return h.hexdigest()


def publish_local(catalog, entries):
    folder = catalog / 'previews'
    folder.mkdir(exist_ok=True)
    review_file = folder / 'reviews.json'
    reviews = json.loads(review_file.read_text(encoding='utf-8')) if review_file.exists() else {}
    rows = ['# Реестр иллюстрированных материалов', '', '[Открыть каталог](../reader/index.html) · [Карточки по темам](../topics.md)', '',
            '[Инвентаризация до начала работы](inventory/baseline.md) · [Проверка исходных превью](inventory/gaps.md) · [Данные инвентаризации](inventory/baseline.json)', '',
            '[Проверка каждого рисунка и замечания по ID](reviews.json) · [Расхождения в числовых условиях A0170 и A0189](evidence/README.md)', '',
            'Единица учёта — карточка. Отчёт, отдельное издание и архив могут относиться к одной работе. Сверка рисунка не означает независимого воспроизведения исследования.', '',
            '| Карточка | Иллюстрации | Чтение и проверка содержания | Дополнительная проверка | Вопросы к материалам |',
            '| --- | --- | --- | --- | --- |']
    for entry in entries:
        key, data = entry['id'], entry['preview']
        card = f'[{key}](../artifacts/{key}/card.md)'
        if not data:
            rows.append(f'| {card} · [Превью](../reader/{key}.html) | — | Ожидает разбора | — | — |')
            continue
        links = [f"[{md(f['title'])}]({key}/figure-{n}.svg)" for n, f in enumerate(data['figures'], 1)]
        review = reviews.get(key, {})
        status = 'Ожидается'
        if review.get('digest') == fingerprint(folder / key, data):
            status = md(review['status'])
            if review.get('lab_sha256'):
                script = catalog / 'reader_assets' / 'labs' / (key + '.js')
                if script.is_file() and sha256(script.read_bytes()).hexdigest() == review['lab_sha256']:
                    status += f' [Интерактив](../reader/{key}.html#lab)'
                else:
                    status = 'Изменился интерактив. Проверку необходимо повторить.'
        check = md(data['reading'] + ' ' + data['check'])
        if (folder / key / 'check.py').is_file():
            check += f' [Код]({key}/check.py)'
        rows.append(f"| {card} · [Превью](../reader/{key}.html) · [Данные]({key}/content.json) | {' · '.join(links)} | {check} | {status} | {md(data['open']) or '—'} |")
    (folder / 'REGISTER.md').write_text('\n'.join(rows) + '\n', encoding='utf-8', newline='\n')
    module('violet_reader').build(catalog / 'reader', entries)
