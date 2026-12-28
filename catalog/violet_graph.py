"""Standalone SVG for directed cycles and two-column permutations."""

from math import hypot
from textwrap import wrap
from xml.sax.saxutils import escape


_COLORS = dict(violet='#C7A7FF', cyan='#82DFEC', muted='#C4BED4', white='#F0EEF5',
               rose='#FFABCA', gold='#FFD484', green='#91E5BA')


def _svg(height, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="800" height="{height}" '
            f'viewBox="0 0 800 {height}" font-family="Segoe UI, sans-serif" '
            'font-size="18" text-anchor="middle" dominant-baseline="central">'
            '<defs><linearGradient id="bg" x2="100%" y2="100%">'
            '<stop stop-color="#0B0912"/><stop offset="1" stop-color="#191426"/>'
            '</linearGradient></defs><rect width="100%" height="100%" fill="url(#bg)"/>'
            + ''.join(body) + '</svg>')


def _text(x, y, lines, color):
    top = y - 12 * (len(lines) - 1)
    return ''.join(f'<text x="{x}" y="{top + 24*i}" fill="{color}">{escape(line)}</text>'
                   for i, line in enumerate(lines))


def _points(points):
    return ' '.join(f'{x:.2f},{y:.2f}' for x, y in points)


def _arrow(route, color):
    # Keep the tip explicit, independent of marker clipping and stroke scaling.
    (u, v), (x, y) = route[-2:]
    length = hypot(x-u, y-v)
    dx, dy = (x-u)/length, (y-v)/length
    bx, by = x-14*dx, y-14*dy
    head = [(x, y), (bx-6*dy, by+6*dx), (bx+6*dy, by-6*dx)]
    shaft = _points(route[:-1] + [(x-11*dx, y-11*dy)])
    return (f'<g fill="none" stroke-linejoin="round"><polyline points="{shaft}" '
            f'stroke="#100D19" stroke-width="6"/><polyline points="{shaft}" '
            f'stroke="{color}" stroke-width="2.5"/>'
            f'<polygon points="{_points(head)}" fill="{color}"/></g>')


def _cycle(labels, colors, reverse):
    # Equal boxes on two rails; the lower rail runs right to left.
    n = len(labels)
    upper = (n+1)//2
    width = min(184, 740//upper - 44)
    lines = [wrap(label, (width-14)//20) for label in labels]
    half = 12 * max(map(len, lines)) + 12
    height = 4*half + 152

    def row(count, y):
        if count == 1:
            return [(400, y)]
        span = 720-width
        return [(400-span/2 + span*i/(count-1), y) for i in range(count)]

    centers = row(upper, 24+half) + row(n-upper, height-24-half)[::-1]
    body = []
    for i, (x, y) in enumerate(centers):
        a, b = centers[(i + (-1 if reverse else 1)) % n]
        if y == b:
            sign = 1 if a > x else -1
            route = [(x+sign*(width/2+5), y), (a-sign*(width/2+8), b)]
        else:
            sign = 1 if b > y else -1
            # Separate the two ports at the apex of a triangle.
            offset = (44 if x > a else -44) if n == 3 else 0
            sx = x-offset if x == 400 else x
            tx = a+offset if a == 400 else a
            route = [(sx, y+sign*(half+5)), (sx, y+sign*(half+32)),
                     (tx, b-sign*(half+32)), (tx, b-sign*(half+8))]
        body.append(_arrow(route, colors[i]))
        body.append(f'<rect x="{x-width/2}" y="{y-half}" width="{width}" '
                    f'height="{2*half}" rx="12" fill="#191426" stroke="{colors[i]}"/>')
        body.append(_text(x, y, lines[i], _COLORS['white']))
    return _svg(height, body)


def _permutation(fig, colors):
    columns = [[wrap(label, 9) for label in fig[key]] for key in ('labels', 'targets')]
    headers = [wrap(fig[key], 10) for key in ('left', 'right')]
    top = 24 + 24*max(map(len, headers))
    body = [_text(x, top/2+6, lines, _COLORS['violet'])
            for x, lines in zip((128, 672), headers)]
    ys = []
    for left, right in zip(*columns):
        half = 12*max(len(left), len(right)) + 10
        ys.append(top+half)
        top += 2*half
    for x, column in zip((128, 672), columns):
        body.extend(_text(x, y, lines, _COLORS['white']) for y, lines in zip(ys, column))
    # Only the middle segments can intersect, exactly once per inversion.
    for i, j in enumerate(fig['mapping']):
        y, target = ys[i], ys[j]
        body.append(f'<circle cx="240" cy="{y}" r="5" fill="{colors[i]}"/>')
        body.append(f'<circle cx="560" cy="{target}" r="5" fill="#C4BED4"/>')
        body.append(_arrow([(248, y), (276, y), (514, target), (548, target)], colors[i]))
    return _svg(top+16, body)


def _valid_text(value):
    return isinstance(value, str) and value.strip() and value.isprintable()


def render(fig: dict) -> str:
    """Render a validated JSON figure; title and caption belong to the reader."""
    if not isinstance(fig, dict) or fig.get('kind') not in ('cycle', 'permutation'):
        raise ValueError('Expected cycle or permutation')
    cycle = fig['kind'] == 'cycle'
    labels = fig.get('labels')
    if not isinstance(labels, list) or not all(map(_valid_text, labels)):
        raise ValueError('Expected nonempty printable labels')
    n = len(labels)
    if n not in (range(3, 11) if cycle else range(2, 17)):
        raise ValueError('Invalid node count')
    groups = fig.get('groups', ['violet']*n)
    if not isinstance(groups, list) or len(groups) != n or not all(
            isinstance(c, str) and c in _COLORS for c in groups):
        raise ValueError('Expected one palette token per source')
    colors = [_COLORS[c] for c in groups]
    if cycle:
        reverse = fig.get('reverse', False)
        if not isinstance(reverse, bool):
            raise ValueError('Expected boolean reverse')
        return _cycle(labels, colors, reverse)
    targets, mapping = fig.get('targets'), fig.get('mapping')
    if not isinstance(targets, list) or len(targets) != n or not all(map(_valid_text, targets)):
        raise ValueError('Expected one target label per source')
    if not all(_valid_text(fig.get(key)) for key in ('left', 'right')):
        raise ValueError('Expected left and right headings')
    if (not isinstance(mapping, list) or len(mapping) != n
            or not all(type(i) is int for i in mapping) or sorted(mapping) != list(range(n))):
        raise ValueError('Expected zero-based permutation')
    return _permutation(fig, colors)
