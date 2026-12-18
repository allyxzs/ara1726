"""Deterministic SVG chart from the demo result."""

from .core import chart_bars


def grafico_svg():
    bars = chart_bars()
    top = max([v for _, v in bars] + [1.0])
    rows = []
    for i, (label, value) in enumerate(bars):
        y = 64 + i * 52
        w = round(560 * value / top, 1)
        rows.append(
            f'<text x="28" y="{y + 22}" fill="#c7d3ee" font-size="17">{label}</text>'
            f'<rect x="230" y="{y}" width="{w}" height="30" rx="8" fill="#fb923c"/>'
            f'<text x="{242 + w}" y="{y + 22}" fill="#ffffff" font-size="17" font-weight="700">{value:.1f}</text>')
    height = 64 + len(bars) * 52 + 24
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="920" height="' + str(height) + '" '
            f'viewBox="0 0 920 {height}"><rect width="920" height="{height}" rx="24" fill="#0b1222"/>'
            f'<text x="28" y="40" fill="#ffffff" font-size="24" font-weight="800">ara1726 Beach Tennis Planner — demo</text>'
            + "".join(rows) + "</svg>\n")
