"""Standalone horizontal bar charts for catalog previews."""

import math
import re
from decimal import Decimal
from html import escape
from textwrap import wrap

_COLORS = ("#C7A7FF", "#82DFEC")


def _text(value, *, empty=False):
    return (isinstance(value, str) and (empty or bool(value.strip()))
            and not re.search(r"[\x00-\x08\x0b\x0c\x0e-\x1f\ud800-\udfff\ufffe\uffff]", value))


def _series(fig: dict) -> list[list[int | float]]:
    if not isinstance(fig, dict) or fig.get("kind") != "bars":
        raise ValueError("Expected a bars figure")
    labels = fig.get("labels")
    if not isinstance(labels, list) or not 2 <= len(labels) <= 16 or not all(map(_text, labels)):
        raise ValueError("Expected 2–16 nonempty labels")
    if not _text(fig.get("unit"), empty=True):
        raise ValueError("Expected a unit string")
    keys = ["values"]
    if "other" in fig or "names" in fig:
        names = fig.get("names")
        if not isinstance(names, list) or len(names) != 2 or not all(map(_text, names)):
            raise ValueError("Expected two series names")
        keys.append("other")
    series: list[list[int | float]] = []
    for key in keys:
        values = fig.get(key)
        if not isinstance(values, list) or len(values) != len(labels):
            raise ValueError("Expected one value per label")
        for value in values:
            if (type(value) not in (int, float) or value < 0
                    or isinstance(value, float) and not math.isfinite(value)):
                raise ValueError("Expected finite nonnegative numbers")
        series.append(values)
    return series


def render(fig: dict) -> str:
    series = _series(fig)
    peak = Decimal(str(max(v for row in series for v in row))) or Decimal(1)
    numbers = [[str(v).removesuffix(".0") if v else "0" for v in row]
               for row in zip(*series)]
    # Reserve one shared column for exact values, including scientific notation.
    span = 736 - 12 * max(len(n) for row in numbers for n in row)
    if span < 300:
        raise ValueError("Number too long for the value column")
    parts = []
    y = 16

    def paragraph(text, x=24, color="#F0EEF5"):
        nonlocal y
        for line in text.splitlines():
            for chunk in wrap(line, width=35, break_on_hyphens=False):
                parts.append(f'<text x="{x}" y="{y+18}" fill="{color}">{escape(chunk)}</text>')
                y += 26

    if len(series) == 2:
        for name, color in zip(fig["names"], _COLORS):
            parts.append(f'<circle cx="32" cy="{y+11}" r="7" fill="{color}"/>')
            paragraph(name, 52, color)
        y += 8
    paragraph(fig["unit"], color="#C4BED4")
    for label, row in zip(fig["labels"], numbers):
        y += 10
        paragraph(label)
        for number, color in zip(row, _COLORS):
            width = Decimal(number) * span / peak
            parts.append(f'<rect class="bar" x="24" y="{y+5}" width="{width}" '
                         f'height="16" fill="{color}"/>')
            parts.append(f'<text x="776" y="{y+19}" text-anchor="end">{number}</text>')
            y += 28
    height = y + 16
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="800" height="{height}" '
        f'viewBox="0 0 800 {height}" font-family="Segoe UI, sans-serif" '
        'font-size="18" fill="#F0EEF5">'
        '<defs><linearGradient id="bg" x2="100%" y2="100%">'
        '<stop stop-color="#0B0912"/><stop offset="1" stop-color="#191426"/>'
        '</linearGradient></defs>'
        f'<rect x="0.5" y="0.5" width="799" height="{height-1}" '
        'fill="url(#bg)" stroke="#34294E"/>'
        + "".join(parts) + "</svg>"
    )
