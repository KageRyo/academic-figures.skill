"""Draw a first draft of Figure 2 with common problems on purpose.

The problems are listed in ../README.md. All coordinates are in millimetres.
Run from this folder: python draft_overview.py
"""

from pathlib import Path

SANS = "Arial, Helvetica, 'Liberation Sans', sans-serif"
INK = "#222222"
LINE = "#6b6b6b"
BORDER = "#8c8c8c"
SIZE = 1.6  # 4.5 pt at 174.6 mm, too small on purpose
WIDTH, HEIGHT = 174.6, 46
OUT = Path(__file__).parent / "draft-fig2.svg"


def text(x, y, lines, size=SIZE, anchor="middle"):
    if isinstance(lines, str):
        lines = [lines]
    step = size * 1.25
    top = y - step * (len(lines) - 1) / 2
    return "\n".join(
        f'<text x="{x:.2f}" y="{top + i * step + size * 0.35:.2f}" '
        f'font-family="{"DejaVu Sans" if "⊗" in line else SANS}" '
        f'font-size="{size}" text-anchor="{anchor}" fill="{INK}">{line}</text>'
        for i, line in enumerate(lines)
    )


def rect(x, y, w, h, label):
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="0.6" fill="#ffffff" '
        f'stroke="{BORDER}" stroke-width="0.25"/>\n' + text(x + w / 2, y + h / 2, label)
    )


def parallelogram(x, y, w, h, label, slant=2.5):
    pts = f"{x + slant},{y} {x + w},{y} {x + w - slant},{y + h} {x},{y + h}"
    return (
        f'<polygon points="{pts}" fill="#ffffff" stroke="{BORDER}" stroke-width="0.25"/>\n'
        + text(x + w / 2, y + h / 2, label)
    )


def diamond(cx, cy, hw, hh, label):
    pts = f"{cx},{cy - hh} {cx + hw},{cy} {cx},{cy + hh} {cx - hw},{cy}"
    return f'<polygon points="{pts}" fill="#ffffff" stroke="{BORDER}" stroke-width="0.25"/>\n' + text(cx, cy, label)


def document(x, y, w, h, label):
    d = (
        f"M{x},{y} H{x + w} V{y + h * 0.82} "
        f"C{x + w * 0.75},{y + h * 0.62} {x + w * 0.3},{y + h * 1.06} {x},{y + h * 0.86} Z"
    )
    return f'<path d="{d}" fill="#ffffff" stroke="{BORDER}" stroke-width="0.25"/>\n' + text(x + w / 2, y + h * 0.42, label)


def arrow(points, label=None, at=None):
    d = "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in points)
    out = f'<path d="{d}" fill="none" stroke="{LINE}" stroke-width="0.25" marker-end="url(#head)"/>'
    if label:
        out += "\n" + text(at[0], at[1], label)
    return out


MAIN = 30   # centre of the image row
TOP = 9     # centre of the text row
H = 10

parts = [
    # text row
    parallelogram(3, TOP - H / 2, 20, H, "Text prompt"),
    rect(30, TOP - H / 2, 22, H, ["CLIP text", "encoder"]),
    arrow([(22.4, TOP), (30, TOP)]),
    arrow([(52, TOP), (86, TOP), (86, MAIN - 7)], "text tokens", (70, TOP - 2)),
    # image row
    parallelogram(3, MAIN - H / 2, 20, H, "Image"),
    rect(30, MAIN - H / 2, 22, H, ["ViT-B/16", "encoder"]),
    rect(57, MAIN - H / 2, 18, H, ["Image tokens F", "32×32×512"]),
    rect(78, MAIN - 7, 24, 14, ["CMFA", "(cross-attn ⊗ g)", "Fusion blocks ×3"]),
    rect(107, MAIN - H / 2, 13, H, "Reshape"),
    rect(124, MAIN - H / 2, 16, H, ["Mask", "decoder"]),
    diamond(150, MAIN, 6.5, 6.5, "Training?"),
    parallelogram(157, 1, 16, 5.5, "GT mask", slant=1.8),
    rect(157, 9, 16, 8, ["Dice + BCE", "loss"]),
    rect(160, MAIN - H / 2, 13, H, ["Sigmoid", "&gt; 0.5"]),
    document(160, 38, 13, 7, "Mask M"),
    arrow([(22.4, MAIN), (30, MAIN)]),
    arrow([(52, MAIN), (57, MAIN)]),
    arrow([(75, MAIN), (78, MAIN)]),
    arrow([(102, MAIN), (107, MAIN)]),
    arrow([(120, MAIN), (124, MAIN)]),
    arrow([(140, MAIN), (143.5, MAIN)]),
    arrow([(150, MAIN - 6.5), (150, 13), (157, 13)], "Yes", (148.2, 19)),
    arrow([(156.5, MAIN), (160, MAIN)], "No", (158.3, MAIN - 1.6)),
    arrow([(165, 6.5), (165, 9)]),
    arrow([(166.5, MAIN + H / 2), (166.5, 38)]),
]

svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}mm" height="{HEIGHT}mm" viewBox="0 0 {WIDTH} {HEIGHT}">
<defs><marker id="head" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">
<path d="M0,1 L9,5 L0,9 Z" fill="{LINE}"/></marker></defs>
<rect width="{WIDTH}" height="{HEIGHT}" fill="#ffffff"/>
{chr(10).join(parts)}
</svg>
"""
OUT.write_text(svg, encoding="utf-8")
print(f"wrote {OUT}")
