"""SVG matrices. The enclosing figure caption supplies the value legend."""
from math import ceil
from xml.etree import ElementTree as ET


_COLORS = {
    "violet": "#C7A7FF", "cyan": "#82DFEC", "muted": "#C4BED4",
    "white": "#F0EEF5", "rose": "#FFA8C6", "gold": "#FFDA88", "green": "#95E6AF",
}


def _extent(label: str) -> int:
    # Reserve a full em plus fallback-font allowance except for ASCII digits.
    return sum(12 if c in "0123456789" else 21 for c in label)


def _label(value, limit):
    return (isinstance(value, str) and 1 <= len(value) <= limit
            and value.isprintable() and bool(value.strip()))


def _validate(fig):
    if not isinstance(fig, dict) or fig.get("kind") != "matrix":
        raise ValueError("Expected kind=matrix")
    for key in ("rows", "cols"):
        labels = fig.get(key)
        if not isinstance(labels, list) or not 1 <= len(labels) <= 16:
            raise ValueError(f"matrix.{key}: expected 1–16 labels")
        if not all(_label(label, 24) for label in labels):
            raise ValueError(f"matrix.{key}: expected short labels (1–24 characters)")
    palette = fig.get("palette")
    if not isinstance(palette, dict) or not all(
        _label(key, 4) and isinstance(token, str) and token in _COLORS
        for key, token in palette.items()
    ):
        raise ValueError("matrix.palette: expected value to color mapping")
    cells = fig.get("cells")
    if not isinstance(cells, list) or len(cells) != len(fig["rows"]):
        raise ValueError("matrix.cells: wrong row count")
    for i, row in enumerate(cells):
        if not isinstance(row, list) or len(row) != len(fig["cols"]):
            raise ValueError(f"matrix.cells[{i}]: wrong column count")
        for j, value in enumerate(row):
            if not _label(value, 4) or value not in palette:
                raise ValueError(f"matrix.cells[{i}][{j}]: expected 1–4 characters in palette")


def render(fig: dict) -> str:
    _validate(fig)
    rows, cols, cells = fig["rows"], fig["cols"], fig["cells"]
    gutter = max(map(_extent, rows)) + 14
    available = 764 - gutter
    minimum = max(40, 12 + max(_extent(v) for row in cells for v in row))
    # Balance consecutive column bands instead of shrinking wide values.
    bands = ceil(len(cols) / (available // minimum))
    count = ceil(len(cols) / bands)
    width = min(available // count, max(112, minimum))
    longest = max(map(_extent, cols))
    rotate = longest + 6 > width
    header = longest + 16 if rotate else 42
    pitch = min(58, width)
    band_height = header + pitch * len(rows) + 20
    height = 12 + bands * band_height
    svg = ET.Element("svg", attrib={"font-family": "Segoe UI, sans-serif",
                                    "font-size": "18", "text-anchor": "middle",
                                    "fill": _COLORS["white"]},
                     xmlns="http://www.w3.org/2000/svg", width="800",
                     height=str(height), viewBox=f"0 0 800 {height}")
    gradient = ET.SubElement(ET.SubElement(svg, "defs"), "linearGradient",
                             id="ground", x2="100%", y2="100%")
    for offset, color in [("0%", "#191426"), ("100%", "#0B0912")]:
        ET.SubElement(gradient, "stop", {"offset": offset, "stop-color": color})
    ET.SubElement(svg, "rect", width="800", height=str(height), fill="url(#ground)")

    def text(x, y, value, **attrs):
        ET.SubElement(svg, "text", x=str(x), y=str(y + 6), **attrs).text = value

    for band, start in enumerate(range(0, len(cols), count)):
        top = 12 + band * band_height
        end = min(start + count, len(cols))
        left = (800 + gutter - width * count) // 2
        for j in range(start, end):
            x = left + (j - start + .5) * width
            y = top + header / 2
            if rotate:
                text(x, y, cols[j], transform=f"rotate(-90 {x} {y})")
            else:
                text(x, y, cols[j])
        for i, label in enumerate(rows):
            y = top + header + i * pitch + pitch // 2
            text(left - 14, y, label, **{"text-anchor": "end"})
            for j in range(start, end):
                value = cells[i][j]
                x = left + (j - start) * width
                ET.SubElement(svg, "rect", x=str(x + 2), y=str(y - pitch // 2 + 2),
                              rx="6", width=str(width - 4), height=str(pitch - 4),
                              fill="#201A30", stroke="#34294E")
                text(x + width / 2, y, value, fill=_COLORS[fig["palette"][value]])
    return ET.tostring(svg, encoding="unicode")
