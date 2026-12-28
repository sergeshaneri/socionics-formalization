"""Standalone SVG tables for catalog previews."""

import unicodedata as ud
from xml.sax.saxutils import escape


_PREFIX = set("в к с у о от на по за из до об для при без во со и а но или не ни № § ( [ «".split())
_OPERATORS = set("= ≠ ≈ ≤ ≥ < > + − × · ∈ ⊆ → ↔ ∘ ±".split())


def _advance(c):
    # Conservative pixel estimates at 18 px, including fallback math fonts.
    if ud.category(c).startswith("M"):
        return 0
    if c.isspace() or c in "il.,:;!|'":
        return 6
    if c in "ШЩЖЮФЫДМшщжюфыWmw@%" or ud.east_asian_width(c) in ("W", "F"):
        return 21
    if c.isdigit():
        return 11
    if c.isupper():
        return 15
    return 12 if c.islower() else 19


def _wrap(text, limit):
    words = text.split(" ")
    groups = []
    previous = ""
    for word in words:
        linked = (previous.lower() in _PREFIX or previous in _OPERATORS
                  or word in _OPERATORS or word in {"—", "–", "%", "°C"})
        if groups and linked and sum(map(_advance, groups[-1] + " " + word)) <= limit:
            groups[-1] += " " + word
        else:
            groups.append(word)
        previous = word

    lines = []
    line = ""
    for group in groups:
        candidate = line + " " + group if line else group
        if sum(map(_advance, candidate)) <= limit:
            line = candidate
            continue
        if line:
            lines.append(line)
        # Only an overlong unbroken token needs character-level splitting.
        line = ""
        width = 0
        for char in group:
            step = _advance(char)
            if width + step > limit:
                lines.append(line)
                line = ""
                width = 0
            line += char
            width += step
    return lines + [line]


def _validate(fig):
    if not isinstance(fig, dict) or fig.get("kind") != "table":
        raise ValueError("Expected a table figure")
    headers, rows = fig.get("headers"), fig.get("rows")
    if not isinstance(headers, list) or not 2 <= len(headers) <= 4:
        raise ValueError("Expected 2–4 headers")
    if not isinstance(rows, list) or not 1 <= len(rows) <= 32:
        raise ValueError("Expected 1–32 rows")
    n = len(headers)
    for row in [headers, *rows]:
        if not isinstance(row, list) or len(row) != n:
            raise ValueError("Row length must match headers")
        for cell in row:
            if (not isinstance(cell, str) or len(cell) > 512 or not cell.strip()
                    or any(c < " " or "\ud800" <= c <= "\udfff" or c in "\ufffe\uffff" for c in cell)):
                raise ValueError("Expected single-line XML text, 1–512 characters")
    indices = fig.get("highlight", [])
    if (not isinstance(indices, list) or len(indices) > len(rows)
            or any(type(i) is not int or not 0 <= i < len(rows) for i in indices)
            or len(set(indices)) != len(indices)):
        raise ValueError("Expected distinct zero-based row indices")
    weights = fig.get("widths", [1] * n)
    if (not isinstance(weights, list) or len(weights) != n
            or any(type(w) not in (int, float) or not 0 < w < float("inf") for w in weights)):
        raise ValueError("Expected a positive finite weight per column")
    scale = max(weights)
    try:
        return [w / scale for w in weights]
    except OverflowError as exc:
        raise ValueError("Incompatible column weights") from exc


def render(fig: dict) -> str:
    weights = _validate(fig)
    rows = [fig["headers"], *fig["rows"]]
    total = sum(weights)
    edges = [16 + round(768 * (sum(weights[:i]) / total)) for i in range(len(weights) + 1)]
    widths = [b - a - 24 for a, b in zip(edges, edges[1:])]
    if min(widths) < 48:
        raise ValueError("Column too narrow for readable text")
    body = []
    y = 16
    for i, row in enumerate(rows):
        cells = [_wrap(cell, width) for cell, width in zip(row, widths)]
        h = 20 + 26 * max(map(len, cells))
        accent = i - 1 in fig.get("highlight", [])
        color = "#C7A7FF" if not i else "#82DFEC" if accent else "#F0EEF5"
        if accent:
            body.append(f'<rect x="16" y="{y}" width="768" height="{h}" fill="#162531"/>')
        if i:
            body.append(f'<path d="M16 {y}H784" stroke="#34294E"/>')
        for left, lines in zip(edges, cells):
            baseline = y + (h - 26 * len(lines)) // 2 + 19
            for line in lines:
                body.append(f'<text x="{left + 12}" y="{baseline}" fill="{color}">'
                            f'{escape(line)}</text>')
                baseline += 26
        y += h
    height = y + 16
    if height > 2400:
        raise ValueError("Table too tall; split into several figures")
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="800" height="{height}" '
        f'viewBox="0 0 800 {height}" font-family="Segoe UI, sans-serif" font-size="18">',
        '<defs><linearGradient id="bg" x2="100%" y2="100%">'
        '<stop stop-color="#0B0912"/><stop offset="1" stop-color="#191426"/>'
        '</linearGradient></defs>',
        '<rect width="800" height="100%" fill="url(#bg)"/>',
    ]
    parts.extend(body)
    parts.append(f'<rect x="16" y="16" width="768" height="{y - 16}" '
                 'fill="none" stroke="#34294E"/>')
    return "\n".join(parts + ["</svg>"])
