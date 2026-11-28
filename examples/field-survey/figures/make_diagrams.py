"""Draw Figure 1 (overview) and Figure 2 (field-check detail) as editable SVG.

All coordinates are in millimetres. Run: python make_diagrams.py
"""

from pathlib import Path

SANS = "DejaVu Sans, Arial, Helvetica, sans-serif"
INK = "#222222"
LINE = "#6b6b6b"
BORDER = "#8c8c8c"
KEY = "#2f3b4c"        # the one dark key module: Field check
KEY_LIGHT = "#e3e8ef"  # the same module where it appears again
RED = "#d62728"        # locator box on the thumbnail
OUT = Path(__file__).parent


def text(x, y, lines, size=2.6, anchor="middle", fill=INK, weight="normal"):
    if isinstance(lines, str):
        lines = [lines]
    step = size * 1.2
    top = y - step * (len(lines) - 1) / 2
    out = []
    for i, line in enumerate(lines):
        base = top + i * step + size * 0.35
        out.append(
            f'<text x="{x:.2f}" y="{base:.2f}" font-family="{SANS}" font-size="{size}" '
            f'font-weight="{weight}" text-anchor="{anchor}" fill="{fill}">{line}</text>'
        )
    return "\n".join(out)


def rect(x, y, w, h, label, fill="#ffffff", color=INK, size=2.6):
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="0.6" fill="{fill}" '
        f'stroke="{BORDER}" stroke-width="0.3"/>\n' + text(x + w / 2, y + h / 2, label, size, fill=color)
    )


def parallelogram(x, y, w, h, label, slant=3, size=2.6):
    pts = f"{x + slant},{y} {x + w},{y} {x + w - slant},{y + h} {x},{y + h}"
    return (
        f'<polygon points="{pts}" fill="#ffffff" stroke="{BORDER}" stroke-width="0.3"/>\n'
        + text(x + w / 2, y + h / 2, label, size)
    )


def diamond(cx, cy, hw, hh, label, fill="#ffffff", color=INK, size=2.6):
    pts = f"{cx},{cy - hh} {cx + hw},{cy} {cx},{cy + hh} {cx - hw},{cy}"
    stroke = KEY if fill == KEY else BORDER
    return (
        f'<polygon points="{pts}" fill="{fill}" stroke="{stroke}" stroke-width="0.3"/>\n'
        + text(cx, cy, label, size, fill=color)
    )


def document(x, y, w, h, label, size=2.4):
    d = (
        f"M{x},{y} H{x + w} V{y + h * 0.82} "
        f"C{x + w * 0.75},{y + h * 0.62} {x + w * 0.3},{y + h * 1.06} {x},{y + h * 0.86} Z"
    )
    return (
        f'<path d="{d}" fill="#ffffff" stroke="{BORDER}" stroke-width="0.3"/>\n'
        + text(x + w / 2, y + h * 0.42, label, size)
    )


def arrow(points, label=None, at=None, anchor="middle", size=2.2):
    pts = " ".join(f"{x},{y}" for x, y in points)
    out = (
        f'<polyline points="{pts}" fill="none" stroke="{LINE}" stroke-width="0.3" '
        f'marker-end="url(#arrow)"/>'
    )
    if label:
        out += "\n" + text(at[0], at[1], label, size, anchor=anchor, fill="#444444")
    return out


def svg(width, height, body, top=0):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}mm" height="{height}mm" viewBox="0 {top} {width} {height}">
<defs>
  <marker id="arrow" viewBox="0 0 10 10" refX="9.5" refY="5" markerWidth="6" markerHeight="6" orient="auto">
    <path d="M0,0 L10,5 L0,10 z" fill="{LINE}"/>
  </marker>
</defs>
<rect y="{top}" width="{width}" height="{height}" fill="#ffffff"/>
{body}
</svg>
"""


def overview_shapes():
    """Figure 1 shapes. Returned as a list so the thumbnail can reuse them."""
    return [
        parallelogram(3, 10, 27, 12, "Batch CSV"),
        arrow([(28.5, 16), (37, 16)]),
        rect(37, 10, 24, 12, "Load records"),
        arrow([(61, 16), (68, 16)]),
        diamond(80, 16, 12, 9, "Field check", fill=KEY, color="#ffffff"),
        arrow([(92, 16), (101, 16)], "Pass", (96.5, 13.4)),
        f'<circle cx="96.5" cy="16" r="0.7" fill="{LINE}"/>',
        rect(101, 10, 24, 12, "Clean records"),
        arrow([(125, 16), (130, 16)]),
        document(130, 10, 18, 13, ["Cleaned", "records"]),
        arrow([(80, 25), (80, 32)], "Fail", (81.8, 28.6), anchor="start"),
        document(67, 32, 26, 13, ["Missing-fields", "list"]),
        arrow([(96.5, 16), (96.5, 50)], "Passing records", (98.3, 36), anchor="start"),
        arrow([(49, 22), (49, 55), (88, 55)], "All loaded records", (68.5, 53.2)),
        rect(88, 50, 30, 10, "Evaluation"),
        arrow([(118, 55), (128, 55)]),
        document(128, 49, 20, 13, ["Batch", "metrics CSV"]),
    ]


def figure1():
    return svg(150, 59, "\n".join(overview_shapes()), top=4.5)


def figure2():
    scale, tx, ty = 0.253, 110, 4
    thumb = (
        f'<g transform="translate({tx},{ty}) scale({scale})">\n'
        + "\n".join(overview_shapes())
        + "\n</g>"
    )
    # Field check in Figure 1 spans x 68-92 and y 7-25; draw the locator box around it.
    lx, ly = tx + 66.5 * scale, ty + 5.5 * scale
    lw, lh = 27 * scale, 21 * scale
    body = [
        text(3, 4, "Draft: v0.3.1 implementation", 2.2, anchor="start", fill="#555555"),
        parallelogram(27, 7, 56, 10, "Loaded observation record"),
        arrow([(55, 17), (55, 21)]),
        diamond(55, 33, 30, 12, ["Do all configured", "required fields", "have a value?"], fill=KEY_LIGHT, size=2.5),
        arrow([(25, 33), (25, 52)], "Yes (pass)", (23.5, 43), anchor="end"),
        rect(8, 52, 34, 10, "Clean records"),
        arrow([(85, 33), (85, 52)], "No (fail)", (86.5, 43), anchor="start"),
        document(68, 52, 34, 13, "Missing-fields list"),
        f'<rect x="{tx - 1}" y="{ty - 1}" width="{150 * scale + 2}" height="{64 * scale + 2}" '
        f'fill="none" stroke="#c8c8c8" stroke-width="0.25"/>',
        thumb,
        f'<rect x="{lx:.2f}" y="{ly:.2f}" width="{lw:.2f}" height="{lh:.2f}" fill="none" '
        f'stroke="{RED}" stroke-width="0.45"/>',
        text(129, 24.5, "Field check in Fig. 1", 2.2, fill="#444444"),
        f'<rect x="108" y="31" width="40" height="16" fill="none" stroke="{BORDER}" '
        f'stroke-width="0.3" stroke-dasharray="1,0.8"/>',
        text(110, 34.5, "Open item", 2.3, anchor="start", weight="bold"),
        text(110, 41, ["pipeline.py v0.3.1 checks", "site_id, date, species.", "Method 3.2 also lists observer."],
             2.1, anchor="start"),
    ]
    return svg(150, 68, "\n".join(body))


if __name__ == "__main__":
    (OUT / "fig1-overview.svg").write_text(figure1())
    (OUT / "fig2-field-check.svg").write_text(figure2())
