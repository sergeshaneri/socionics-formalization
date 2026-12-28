"""Read-only checks for an already generated catalog/reader (Python 3.11+)."""
import argparse
import json
from pathlib import Path
import re
import sys

from html.parser import HTMLParser
from urllib.parse import unquote, urlsplit

VOID = set('area base br col embed hr img input link meta param source track wbr'.split())
URL_ATTRS = set('href src poster action formaction cite background xlink:href longdesc manifest'.split())


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.stack = []
        self.links = []
        self.rows = {}
        self.figures = []
        self.hrefs = []
        self.anchors = set()
        self.duplicates = set()
        self.images = 0
        self.feed(path.read_text('utf8'))
        self.close()

    def link(self, url, *groups):
        self.links.append((self.getpos()[0], url, groups))

    def css(self, text):
        for match in re.finditer(r'''(?i)(?:url\(\s*|@import\s+)(?:"([^"]*)"|'([^']*)'|([^\s)]+))''', text):
            self.link(next(value for value in match.groups() if value is not None))

    def handle_data(self, data):
        if self.stack and self.stack[-1][0] == 'style':
            self.css(data)

    def handle_starttag(self, tag, attrs):
        if tag == 'base':
            raise ValueError('base not allowed in reader')
        _, row, figure = self.stack[-1] if self.stack else (None, None, None)
        fields = dict(attrs)
        if 'data-id' in fields:
            row = []
            self.rows.setdefault(fields['data-id'], []).append(row)
        if tag == 'figure':
            figure = []
            self.figures.append(figure)
        if tag == 'img':
            self.images += 1
        if tag == 'meta' and (fields.get('http-equiv') or '').lower() == 'refresh':
            refresh = re.split(r';\s*(?:url\s*=\s*)?', fields.get('content') or '', 1, flags=re.I)
            if len(refresh) == 2:
                self.link(refresh[1].strip().strip("\"'"))
        if tag not in VOID:
            self.stack.append((tag, row, figure))
        for name, value in attrs:
            value = value or ''
            if name == 'id' or (tag == 'a' and name == 'name'):
                if name == 'id' and value in self.anchors:
                    self.duplicates.add(value)
                self.anchors.add(value)
            elif tag == 'a' and name == 'href':
                self.link(value, self.hrefs, row)
            elif tag == 'img' and name == 'src':
                self.link(value, figure)
            elif name in URL_ATTRS or (tag == 'object' and name == 'data'):
                self.link(value)
            elif name in ('srcset', 'imagesrcset'):
                for candidate in value.split(','):
                    self.link((candidate.split() or [''])[0])
            elif name == 'style':
                self.css(value)
            elif name == 'ping':
                for url in value.split():
                    self.link(url)

    def handle_endtag(self, tag):
        for i in reversed(range(len(self.stack))):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                break


def decode(text):
    if re.search(r'%(?![0-9a-fA-F]{2})', text):
        raise ValueError('invalid percent escape')
    return unquote(text, errors='strict')


def target(root, page, url):
    parts = urlsplit(url.strip())
    path = decode(parts.path)
    if (not url.strip() or parts.scheme or parts.netloc or path.startswith('/')
            or re.search(r'[:\\\x00-\x1f]', path)):
        raise ValueError('expected local relative URL')
    dest = page if not path else page.parent
    for part in path.split('/'):
        if part == '..':
            if dest == root:
                raise ValueError('outside repository')
            dest = dest.parent
        elif part not in ('', '.'):
            dest = confined(root, dest / part)
    if not dest.is_file() or path.endswith('/'):
        raise ValueError('missing file')
    return dest, decode(parts.fragment)


def check_links(root, reader, errors):
    pages = {}
    for path in sorted(reader.iterdir()):
        if path.suffix.lower() == '.html':
            pages[path] = Page(confined(root, path))
    cache = pages.copy()
    for path, page in pages.items():
        for anchor in sorted(page.duplicates):
            errors.append(f'{path.name}: duplicate id {anchor}')
        for line, url, groups in page.links:
            try:
                dest, fragment = target(root, path, url)
                for group in groups:
                    if group is not None:
                        group.append(dest)
                if fragment and dest.suffix.lower() in ('.html', '.htm'):
                    if dest not in cache:
                        cache[dest] = Page(dest)
                    if fragment not in cache[dest].anchors:
                        raise ValueError('missing HTML fragment')
            except (ValueError, OSError, RuntimeError) as exc:
                errors.append(f'{path.name}:{line}: {url}: {exc}')
    return pages


def check_identity(catalog, pages, ids, counts, errors):
    reader = catalog / 'reader'
    actual = {path.name for path in pages}
    expected = {'index.html'} | {f'{key}.html' for key in counts} | ({f'{key}.html' for key in ids} & actual)
    for name in sorted(expected - actual):
        errors.append(f'missing {name}')
    for name in sorted(actual - expected):
        errors.append(f'unexpected {name}')
    index = pages.get(reader / 'index.html')
    if index:
        for key, rows in index.rows.items():
            if key not in ids or len(rows) != 1:
                errors.append(f'index.html: unexpected or duplicate data-id={key}')
        if catalog / 'previews/REGISTER.md' not in index.hrefs:
            errors.append('index.html: missing link to previews/REGISTER.md')
    for key in sorted(ids):
        card = catalog / 'artifacts' / key / 'card.md'
        path = reader / f'{key}.html'
        required = path if path in pages or key in counts else card
        if index and not any(required in row for row in index.rows.get(key, [])):
            errors.append(f'index.html: {key} needs {required.relative_to(catalog).as_posix()}')
        if path not in pages:
            continue
        page = pages[path]
        if card not in page.hrefs:
            errors.append(f'{path.name}: missing link to artifacts/{key}/card.md')
        if page.images != counts.get(key, 0):
            errors.append(f'{path.name}: {page.images} images, expected {counts.get(key, 0)}')
        if len(page.figures) != counts.get(key, 0):
            errors.append(f'{path.name}: {len(page.figures)} figures, expected {counts.get(key, 0)}')
        for number, images in enumerate(page.figures, 1):
            svg = catalog / 'previews' / key / f'figure-{number}.svg'
            if images != [svg]:
                errors.append(f'{path.name}: expected one image {svg.name} for {key}')


def confined(root, path):
    if not path.resolve().is_relative_to(root):
        raise ValueError(f'outside repository: {path.name}')
    return path


def audit(root, partial):
    catalog = confined(root, root / 'catalog')
    reader = confined(root, catalog / 'reader')
    previews = confined(root, catalog / 'previews')
    registry = json.loads(confined(root, catalog / 'registry.json').read_text('utf8'))
    ids = set()
    for item in registry['artifacts']:
        key = item['id']
        if not re.fullmatch('A[0-9]{4}', key) or key in ids:
            raise ValueError(f'invalid or repeated registry id: {key!r}')
        ids.add(key)
    counts = {}
    errors = []
    for folder in sorted(previews.iterdir()):
        if not confined(root, folder).is_dir():
            continue
        source = confined(root, folder / 'content.json')
        if not source.exists():
            continue
        key = folder.name
        content = json.loads(source.read_text('utf8'))
        if key not in ids or content['id'] != key or not isinstance(content['figures'], list):
            errors.append(f'{key}: invalid content.json id or figures')
            continue
        counts[key] = len(content['figures'])
        expected = {f'figure-{i}.svg' for i in range(1, counts[key] + 1)}
        for svg in sorted(folder.glob('figure-*.svg')):
            if svg.name not in expected:
                errors.append(f'{key}: unexpected {svg.name}')
    if not counts:
        errors.append('no previews')
    if not partial:
        for key in sorted(ids - counts.keys()):
            errors.append(f'{key}: missing content.json')
    pages = check_links(root, reader, errors)
    check_identity(catalog, pages, ids, counts, errors)
    print(f'pages={len(pages)} links={sum(len(p.links) for p in pages.values())} previews={len(counts)}/{len(ids)} errors={len(errors)}')
    for error in errors:
        print(error, file=sys.stderr)
    return int(bool(errors))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument('--partial', action='store_true', help='allow IDs with only a legacy card')
    modes.add_argument('--final', action='store_true', help='require all registry IDs (default)')
    args = parser.parse_args()
    try:
        return audit(args.root.resolve(strict=True), args.partial)
    except (ValueError, OSError, KeyError, TypeError, RuntimeError) as exc:
        print(f'error: {exc}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
