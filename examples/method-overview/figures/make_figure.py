"""Draw Figure 2 (method overview) as an editable SVG, from the drawing brief in ../plan.md.

All coordinates are in millimetres. The input image and the masks are illustrations
drawn by this script. Run from this folder: python make_figure.py
"""

from pathlib import Path

WIDTH, HEIGHT = 174.6, 80.5
OUT = Path(__file__).parent / "fig2-method-overview.svg"

SANS = "Arial, Helvetica, 'Liberation Sans', sans-serif"
SERIF = "'Times New Roman', Times, 'Liberation Serif', serif"
SCRIPT = "'Cambria Math', 'STIX Two Math', 'DejaVu Serif', serif"  # for the script L of the loss
PT = 0.3528  # 1 pt in mm
PANEL, NAME, LABEL = 7.5 * PT, 6.5 * PT, 6 * PT   # the three text sizes
SUB = 0.8                                          # subscript scale

INK = "#262626"
LINE = "#3d3d3d"
MUTED = "#666666"
FROZEN_FILL, FROZEN_EDGE = "#e6e6e6", "#8c8c8c"
TRAINED_EDGE = "#555555"
ACCENT = "#5b3f8c"                            # CMFA, the contribution
ACCENT_EDGE = "#7a5daa"
ACCENT_PALE = "#f2ecf8"
IMG_FILL, IMG_EDGE = "#9dc3e6", "#5b8db8"     # image tokens
TXT_FILL, TXT_EDGE, TXT_PALE = "#f4b183", "#d0874c", "#fdf1e6"   # text tokens and the text path
TRAIN_FILL, TRAIN_EDGE = "#f3f3f3", "#cfcfcf"
MASK_BG = "#555555"
DASH = "0.9 0.6"                              # dashed lines mean "used only in training"
FLAME, SNOW = "#e0533d", "#4f7fb0"

parts = []


def add(s):
    parts.append(s)


# ---------- text ----------

def text(x, y, s, size=LABEL, anchor="middle", fill=INK, weight="normal", style="normal"):
    add(f'<text x="{x:.2f}" y="{y + size * 0.35:.2f}" font-family="{SANS}" font-size="{size:.3f}" '
        f'font-weight="{weight}" font-style="{style}" text-anchor="{anchor}" fill="{fill}">{s}</text>')


def lines(x, y, rows, size=LABEL, **kw):
    step = size * 1.2
    top = y - step * (len(rows) - 1) / 2
    for i, row in enumerate(rows):
        text(x, top + i * step, row, size, **kw)


def math(x, y, runs, size=LABEL, anchor="middle", fill=INK):
    """runs: (string, kind) pairs. kind: i italic, r roman, s roman subscript,
    t sans-serif text, c script letter."""
    out, shift = [], 0.0
    for s, kind in runs:
        attrs = {"i": ' font-style="italic"', "t": f' font-family="{SANS}"',
                 "c": f' font-family="{SCRIPT}"', "s": f' font-size="{size * SUB:.3f}"'}.get(kind, "")
        if kind == "s" and not shift:
            shift = size * 0.25
            attrs += f' dy="{shift:.3f}"'
        elif kind != "s" and shift:
            attrs += f' dy="{-shift:.3f}"'
            shift = 0.0
        out.append(f"<tspan{attrs}>{s}</tspan>")
    add(f'<text x="{x:.2f}" y="{y + size * 0.33:.2f}" font-family="{SERIF}" font-size="{size:.3f}" '
        f'text-anchor="{anchor}" fill="{fill}" xml:space="preserve">{"".join(out)}</text>')


def bar_symbol(x, y, s, size=LABEL):
    """An italic symbol with a bar over it, such as T-bar."""
    math(x, y, [(s, "i")], size)
    add(f'<line x1="{x - size * 0.22:.2f}" y1="{y - size * 0.5:.2f}" x2="{x + size * 0.34:.2f}" '
        f'y2="{y - size * 0.5:.2f}" stroke="{INK}" stroke-width="0.14"/>')


# ---------- shapes ----------

def box(x, y, w, h, fill="#ffffff", edge=TRAINED_EDGE, rx=1.0, width=0.25, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    add(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{rx}" '
        f'fill="{fill}" stroke="{edge}" stroke-width="{width}"{d}/>')


def tokens(x, y, n, fill, edge, size=2.2, gap=0.5, vertical=True):
    """A column (or row) of n token squares starting at (x, y). Returns its length."""
    for i in range(n):
        dx, dy = (0, i * (size + gap)) if vertical else (i * (size + gap), 0)
        add(f'<rect x="{x + dx:.2f}" y="{y + dy:.2f}" width="{size}" height="{size}" rx="0.3" '
            f'fill="{fill}" stroke="{edge}" stroke-width="0.18"/>')
    return n * size + (n - 1) * gap


def snowflake(cx, cy, r=0.95, color=SNOW):
    out = []
    for k in range(3):
        rot = f' transform="rotate({k * 60})"'
        out.append(f'<line x1="{-r}" y1="0" x2="{r}" y2="0"{rot}/>')
        for sgn in (1, -1):
            out.append(f'<polyline points="{sgn * r * 0.55},{-r * 0.28} {sgn * r * 0.8},0 '
                       f'{sgn * r * 0.55},{r * 0.28}" fill="none"{rot}/>')
    add(f'<g transform="translate({cx:.2f},{cy:.2f})" stroke="{color}" stroke-width="0.2" '
        f'stroke-linecap="round">{"".join(out)}</g>')


def flame(cx, cy, s=1.7, color=FLAME):
    outer = ("M0,-0.5 C0.08,-0.28 0.36,-0.14 0.36,0.14 C0.36,0.36 0.2,0.5 0,0.5 "
             "C-0.2,0.5 -0.36,0.36 -0.36,0.14 C-0.36,-0.04 -0.22,-0.12 -0.16,-0.26 "
             "C-0.1,-0.14 -0.06,-0.1 0,-0.5 Z")
    inner = ("M0,-0.02 C0.06,0.1 0.17,0.18 0.17,0.3 C0.17,0.42 0.09,0.48 0,0.48 "
             "C-0.09,0.48 -0.17,0.42 -0.17,0.3 C-0.17,0.18 -0.06,0.12 0,-0.02 Z")
    add(f'<g transform="translate({cx:.2f},{cy:.2f}) scale({s})"><path d="{outer}" fill="{color}"/>'
        f'<path d="{inner}" fill="#ffffff" opacity="0.55"/></g>')


def badge(cx, cy, kind, edge):
    """A frozen or trained marker on the corner of a module."""
    add(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="1.35" fill="#ffffff" stroke="{edge}" stroke-width="0.2"/>')
    if kind == "frozen":
        snowflake(cx, cy, 0.9)
    else:
        flame(cx, cy + 0.05, 1.75)


def op(cx, cy, kind, r=1.7, edge=LINE):
    add(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r}" fill="#ffffff" stroke="{edge}" stroke-width="0.22"/>')
    k = r * 0.6
    if kind == "add":
        add(f'<path d="M{cx - k:.2f},{cy:.2f} H{cx + k:.2f} M{cx:.2f},{cy - k:.2f} V{cy + k:.2f}" '
            f'stroke="{edge}" stroke-width="0.22"/>')
    elif kind == "mul":
        add(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r * 0.24:.2f}" fill="{edge}"/>')
    elif kind == "cat":
        text(cx, cy - 0.05, "c", size=r * 1.25, fill=edge)
    elif kind == "sigma":
        math(cx, cy - 0.15, [("σ", "i")], size=r * 1.35, fill=edge)


MARKERS = {LINE: "a-dark", TXT_EDGE: "a-txt", MUTED: "a-muted"}


def arrow(points, color=LINE, width=0.25, dash=None, head=True):
    d = "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in points)
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    if head:
        extra += f' marker-end="url(#{MARKERS[color]})"'
    add(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linejoin="round"{extra}/>')


def dot(x, y, color=LINE, r=0.45):
    add(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{color}"/>')


# ---------- illustrations: a synthetic scene and its masks ----------

CYL = (0.33, 0.42, 0.72, 0.13, 0.045)  # target cylinder: centre x, top y, bottom y, radii (unit square)


def cylinder_path(x, y, s):
    cx, ty, by, rx, ry = CYL
    return (f"M{x + (cx - rx) * s:.3f},{y + ty * s:.3f} V{y + by * s:.3f} "
            f"A{rx * s:.3f},{ry * s:.3f} 0 0 0 {x + (cx + rx) * s:.3f},{y + by * s:.3f} "
            f"V{y + ty * s:.3f} A{rx * s:.3f},{ry * s:.3f} 0 0 0 {x + (cx - rx) * s:.3f},{y + ty * s:.3f} Z")


def scene(x, y, s, grid=4):
    cx, ty, _, rx, ry = CYL

    def pt(u, v):
        return f"{x + u * s:.2f},{y + v * s:.2f}"

    g = [
        f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="url(#floor)"/>',
        f'<ellipse cx="{x + 0.40 * s:.2f}" cy="{y + 0.74 * s:.2f}" rx="{0.17 * s:.2f}" ry="{0.05 * s:.2f}" fill="#7d838a" opacity="0.45"/>',
        f'<ellipse cx="{x + 0.77 * s:.2f}" cy="{y + 0.80 * s:.2f}" rx="{0.17 * s:.2f}" ry="{0.05 * s:.2f}" fill="#7d838a" opacity="0.45"/>',
        f'<ellipse cx="{x + 0.74 * s:.2f}" cy="{y + 0.47 * s:.2f}" rx="{0.09 * s:.2f}" ry="{0.03 * s:.2f}" fill="#7d838a" opacity="0.4"/>',
        f'<circle cx="{x + 0.72 * s:.2f}" cy="{y + 0.38 * s:.2f}" r="{0.1 * s:.2f}" fill="url(#sphere)"/>',
        f'<polygon points="{pt(0.58, 0.55)} {pt(0.84, 0.55)} {pt(0.84, 0.80)} {pt(0.58, 0.80)}" fill="#3f6fb4"/>',
        f'<polygon points="{pt(0.58, 0.55)} {pt(0.66, 0.47)} {pt(0.92, 0.47)} {pt(0.84, 0.55)}" fill="#7da3dc"/>',
        f'<polygon points="{pt(0.84, 0.55)} {pt(0.92, 0.47)} {pt(0.92, 0.72)} {pt(0.84, 0.80)}" fill="#2d5590"/>',
        f'<path d="{cylinder_path(x, y, s)}" fill="url(#cyl)"/>',
        f'<ellipse cx="{x + cx * s:.2f}" cy="{y + ty * s:.2f}" rx="{rx * s:.2f}" ry="{ry * s:.2f}" fill="#e3897f"/>',
    ]
    step = s / grid
    for i in range(1, grid):
        g.append(f'<line x1="{x + i * step:.2f}" y1="{y}" x2="{x + i * step:.2f}" y2="{y + s}" '
                 f'stroke="#ffffff" stroke-width="0.18" opacity="0.9"/>')
        g.append(f'<line x1="{x}" y1="{y + i * step:.2f}" x2="{x + s}" y2="{y + i * step:.2f}" '
                 f'stroke="#ffffff" stroke-width="0.18" opacity="0.9"/>')
    add(f'<clipPath id="scene-clip"><rect x="{x}" y="{y}" width="{s}" height="{s}"/></clipPath>')
    add(f'<g clip-path="url(#scene-clip)">{"".join(g)}</g>')
    add(f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="none" stroke="#9a9a9a" stroke-width="0.15"/>')


def mask(x, y, s, edge="#9a9a9a", dash=None):
    add(f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{MASK_BG}"/>')
    add(f'<path d="{cylinder_path(x, y, s)}" fill="#ffffff"/>')
    d = f' stroke-dasharray="{dash}"' if dash else ""
    add(f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="none" stroke="{edge}" stroke-width="0.2"{d}/>')


# ======================= (a) overview =======================

YM, YT = 14.5, 34.0          # centres of the image row and the text row
text(1.0, 2.2, "(a)", PANEL, anchor="start", weight="bold")

# inputs
scene(3, YM - 8, 16)
math(11.0, YM + 10.2, [("Image ", "t"), ("I", "i"), (",  ", "r"), ("H", "i"), (" × ", "r"), ("W", "i"), (" × 3", "r")])
box(1.5, YT - 4.5, 19, 9, fill=TXT_PALE, edge=TXT_EDGE, rx=1.2, width=0.22)
text(11.0, YT - 2.1, "Text prompt", LABEL, fill=MUTED)
text(11.0, YT + 1.8, "“the red cylinder”", LABEL, style="italic")

# frozen encoders
ENC = (23.5, 40.5)
EC = (ENC[0] + ENC[1]) / 2
box(ENC[0], YM - 6.5, ENC[1] - ENC[0], 13, fill=FROZEN_FILL, edge=FROZEN_EDGE)
lines(EC, YM - 1.1, ["Image", "encoder"], NAME)
text(EC, YM + 3.7, "ViT-B/16", LABEL, fill=MUTED)
badge(ENC[1] - 0.4, YM - 6.5 + 0.4, "frozen", FROZEN_EDGE)
box(ENC[0], YT - 4.5, ENC[1] - ENC[0], 9, fill=FROZEN_FILL, edge=FROZEN_EDGE)
text(EC, YT - 1.3, "Text encoder", NAME)
text(EC, YT + 2.1, "CLIP", LABEL, fill=MUTED)
badge(ENC[1] - 0.4, YT - 4.5 + 0.4, "frozen", FROZEN_EDGE)
arrow([(19, YM), (ENC[0], YM)])
arrow([(20.5, YT), (ENC[0], YT)])

# image tokens F
FX = 44.0
tokens(FX, YM - 5.55, 4, IMG_FILL, IMG_EDGE, size=2.4, gap=0.5)
math(FX + 1.2, YM - 8.2, [("F", "i")])
math(FX + 1.2, YM + 9.0, [("32 × 32 × 768", "r")])
arrow([(ENC[1], YM), (FX - 0.4, YM)])

# text projection and text tokens T
LIN = (44.0, 56.5)
box(LIN[0], YT - 3.8, LIN[1] - LIN[0], 7.6, fill=TXT_PALE, edge=TXT_EDGE)
text((LIN[0] + LIN[1]) / 2, YT - 1.3, "Linear", NAME)
math((LIN[0] + LIN[1]) / 2, YT + 2.0, [("512 → 768", "r")], fill=MUTED)
badge(LIN[1] - 0.4, YT - 3.8 + 0.4, "trained", TXT_EDGE)
arrow([(ENC[1], YT), (LIN[0], YT)])
TX = 60.0
row_w = tokens(TX, YT - 1.1, 4, TXT_FILL, TXT_EDGE, vertical=False)
math(TX + row_w / 2, YT - 3.8, [("T", "i")])
math(TX + row_w / 2, YT + 3.9, [("L", "i"), (" × 768", "r")])
arrow([(LIN[1], YT), (TX - 0.4, YT)])

# CMFA: fusion blocks 1 to N in sequence, and every block gets the same T
BAND = (55.0, 3.0, 94.5, 25.5)
box(BAND[0], BAND[1], BAND[2] - BAND[0], BAND[3] - BAND[1], fill=ACCENT_PALE, edge=ACCENT_EDGE, rx=1.8, width=0.3)
text(BAND[0] + 1.6, BAND[1] + 2.4, "CMFA (ours)", NAME, anchor="start", fill=ACCENT, weight="bold")
CARD_W, CARD_H = 12.0, 11.5
cards = [58.5, 79.5]
for cx0, n in zip(cards, ["1", "N"]):
    box(cx0, YM - CARD_H / 2, CARD_W, CARD_H, fill=ACCENT, edge=ACCENT, rx=1.0)
    lines(cx0 + CARD_W / 2, YM + 0.2, ["Fusion", f"block {n}"], NAME, fill="#ffffff", weight="bold")
    badge(cx0 + CARD_W - 0.4, YM - CARD_H / 2 + 0.4, "trained", ACCENT)
for x in (73.8, 75.0, 76.2):
    dot(x, YM, ACCENT, r=0.3)
arrow([(FX + 2.4, YM), (cards[0], YM)])
arrow([(cards[0] + CARD_W, YM), (72.8, YM)], head=False)
arrow([(77.2, YM), (cards[1], YM)])
BUS, RISER = 23.0, 75.0
taps = [c + CARD_W / 2 for c in cards]
arrow([(TX + row_w + 0.2, YT), (RISER, YT), (RISER, BUS)], TXT_EDGE, width=0.3, head=False)
add(f'<line x1="{taps[0]:.2f}" y1="{BUS}" x2="{taps[-1]:.2f}" y2="{BUS}" stroke="{TXT_EDGE}" stroke-width="0.3"/>')
dot(RISER, BUS, TXT_EDGE, r=0.5)
for t in taps:
    arrow([(t, BUS), (t, YM + CARD_H / 2)], TXT_EDGE, width=0.3)

# reshape to a feature map
FM = (106.0, 6.0, 9.0, 2.4)  # x, width, height, slant
arrow([(cards[1] + CARD_W, YM), (FM[0] - 0.4, YM)])
text((BAND[2] + FM[0]) / 2, YM - 1.8, "reshape", LABEL, fill=MUTED)
x0, fw, fh, sk = FM
y0 = YM - fh / 2
add(f'<polygon points="{x0:.2f},{y0 + sk:.2f} {x0 + fw:.2f},{y0:.2f} {x0 + fw:.2f},{y0 + fh - sk:.2f} '
    f'{x0:.2f},{y0 + fh:.2f}" fill="{IMG_FILL}" stroke="{IMG_EDGE}" stroke-width="0.2"/>')
for i in range(1, 4):
    t = i / 4
    add(f'<line x1="{x0 + fw * t:.2f}" y1="{y0 + sk * (1 - t):.2f}" x2="{x0 + fw * t:.2f}" '
        f'y2="{y0 + fh - sk * t:.2f}" stroke="{IMG_EDGE}" stroke-width="0.12"/>')
    add(f'<line x1="{x0:.2f}" y1="{y0 + sk + (fh - sk) * t:.2f}" x2="{x0 + fw:.2f}" '
        f'y2="{y0 + (fh - sk) * t:.2f}" stroke="{IMG_EDGE}" stroke-width="0.12"/>')
math(x0 + fw / 2, YM + 9.0, [("32 × 32", "r")])

# mask decoder: a trapezoid that widens to show upsampling
DEC = (115.5, 128.5)
add(f'<polygon points="{DEC[0]},{YM - 4} {DEC[1]},{YM - 7.5} {DEC[1]},{YM + 7.5} {DEC[0]},{YM + 4}" '
    f'fill="#ffffff" stroke="{TRAINED_EDGE}" stroke-width="0.25" stroke-linejoin="round"/>')
lines((DEC[0] + DEC[1]) / 2 + 0.5, YM, ["Mask", "decoder"], NAME)
badge(DEC[1] - 0.2, YM - 7.5 + 0.6, "trained", TRAINED_EDGE)
arrow([(x0 + fw, YM), (DEC[0], YM)])
math(DEC[1], YM + 10.0, [("H", "i"), ("/4 × ", "r"), ("W", "i"), ("/4", "r")], anchor="end")

# bilinear upsampling to H x W logits, then the inference and training branches
BR = 144.5
arrow([(DEC[1], YM), (BR, YM)], head=False)
text((DEC[1] + BR) / 2, YM - 1.8, "bilinear", LABEL, fill=MUTED)
math((DEC[1] + BR) / 2, YM + 2.0, [("H", "i"), (" × ", "r"), ("W", "i"), (" logits", "t")], fill=MUTED)
dot(BR, YM)
OPX, OPW = 146.8, 9.6
box(OPX, YM - 3.2, OPW, 6.4, edge=LINE, rx=0.8, width=0.22)
math(OPX + OPW / 2, YM, [("σ", "i"), (",  &gt; 0.5", "r")], NAME)
text(OPX + OPW / 2, YM - 5.0, "inference", LABEL, fill=MUTED, style="italic")
arrow([(BR, YM), (OPX, YM)])
MK = 159.6
mask(MK, YM - 7, 14)
arrow([(OPX + OPW, YM), (MK, YM)])
math(166.6, YM + 10.2, [("Mask ", "t"), ("M", "i"), (",  ", "r"), ("H", "i"), (" × ", "r"), ("W", "i")])

# training only
TB = (118.0, 27.5, 173.6, 41.5)
box(TB[0], TB[1], TB[2] - TB[0], TB[3] - TB[1], fill=TRAIN_FILL, edge=TRAIN_EDGE, rx=1.5, width=0.2)
LOSS = (130.0, 30.6, 158.5, 38.2)
LY = (LOSS[1] + LOSS[3]) / 2
lines(TB[0] + 1.6, LY, ["Training", "only"], LABEL, anchor="start", fill=MUTED, style="italic")
box(LOSS[0], LOSS[1], LOSS[2] - LOSS[0], LOSS[3] - LOSS[1], edge=MUTED, rx=0.8, width=0.22, dash=DASH)
math((LOSS[0] + LOSS[2]) / 2, LY,
     [("ℒ", "c"), (" = ", "r"), ("ℒ", "c"), ("Dice", "s"), (" + ", "r"), ("λ", "i"), ("ℒ", "c"), ("BCE", "s"),
      ("   (3)", "r")], PANEL)
mask(162.5, 29.2, 8.0, edge=MUTED, dash=DASH)
text(166.5, 39.4, "Ground truth", LABEL, fill=MUTED)
arrow([(BR, YM), (BR, LOSS[1])], MUTED, dash=DASH)
arrow([(162.5, LY), (LOSS[2], LY)], MUTED, dash=DASH)

# ======================= (b) one fusion block =======================

PB = (2.0, 45.5, 118.5, 79.8)
text(1.0, 43.6, "(b)", PANEL, anchor="start", weight="bold")
text(6.4, 43.6, "Inside one fusion block", NAME, anchor="start", fill=ACCENT, weight="bold")
box(PB[0], PB[1], PB[2] - PB[0], PB[3] - PB[1], fill=ACCENT_PALE, edge=ACCENT_EDGE, rx=1.8, width=0.3)

YR, YTA, YB, YG, YTB = 49.3, 53.2, 60.0, 68.6, 75.4   # residual, T above, main, gate, T below
BH = 7.0


def module(x, w, label, y=YB, h=BH):
    box(x, y - h / 2, w, h, edge=ACCENT_EDGE, rx=0.8)
    text(x + w / 2, y, label, NAME)


# image tokens in, LN, cross-attention
tokens(5.0, YB - 3.8, 3, IMG_FILL, IMG_EDGE)
math(6.1, YB - 6.1, [("F", "i")])
S1 = 11.5
arrow([(7.6, YB), (S1, YB)], head=False)
dot(S1, YB)
module(14.0, 6.5, "LN")
arrow([(S1, YB), (14.0, YB)])
CA = (24.5, 46.0)
module(CA[0], CA[1] - CA[0], "Cross-attention")
arrow([(20.5, YB), (CA[0], YB)])
math(22.5, YB - 1.6, [("Q", "i")])

# T above, as keys and values
TAX = 31.5
tokens(TAX, YTA - 1.1, 3, TXT_FILL, TXT_EDGE, vertical=False)
math(TAX - 1.5, YTA, [("T", "i")], anchor="end")
arrow([(TAX + 3.8, YTA + 1.1), (TAX + 3.8, YB - BH / 2)], TXT_EDGE, width=0.3)
math(TAX + 9.2, YTA + 0.1, [("K", "i"), (", ", "r"), ("V", "i")], anchor="start")

# gated residual update, then LN, FFN and the second residual
MUL, ADD1, S2, ADD2 = 51.0, 57.5, 62.5, 92.0
op(MUL, YB, "mul")
arrow([(CA[1], YB), (MUL - 1.7, YB)])
op(ADD1, YB, "add")
arrow([(MUL + 1.7, YB), (ADD1 - 1.7, YB)])
arrow([(S1, YB), (S1, YR), (ADD1, YR), (ADD1, YB - 1.7)], width=0.2)
arrow([(ADD1 + 1.7, YB), (S2, YB)], head=False)
dot(S2, YB)
math((ADD1 + S2) / 2 + 0.4, YB + 2.2, [("F", "i"), ("′", "r")])
module(65.5, 6.5, "LN")
arrow([(S2, YB), (65.5, YB)])
module(76.0, 11.0, "FFN")
arrow([(72.0, YB), (76.0, YB)])
op(ADD2, YB, "add")
arrow([(87.0, YB), (ADD2 - 1.7, YB)])
arrow([(S2, YB), (S2, YR), (ADD2, YR), (ADD2, YB - 1.7)], width=0.2)
OUTX = 97.0
tokens(OUTX, YB - 3.8, 3, IMG_FILL, IMG_EDGE)
arrow([(ADD2 + 1.7, YB), (OUTX - 0.4, YB)])
math(OUTX + 1.1, YB - 6.1, [("F", "i"), ("″", "r")])
lines(OUTX + 3.6, YB, ["to the next block", "or to reshape"], LABEL, anchor="start", fill=MUTED)

# gate: g = sigma(W_g [F; T-bar]), computed from F before LN
CAT, SIG = 29.0, 47.0
arrow([(S1, YB), (S1, YG), (CAT - 1.7, YG)])
op(CAT, YG, "cat")
box(33.5, YG - 2.9, 8.5, 5.8, edge=ACCENT_EDGE, rx=0.8)
math(37.75, YG - 0.2, [("W", "i"), ("g", "s")], PANEL)
arrow([(CAT + 1.7, YG), (33.5, YG)])
op(SIG, YG, "sigma")
arrow([(42.0, YG), (SIG - 1.7, YG)])
arrow([(SIG + 1.7, YG), (MUL, YG), (MUL, YB + 1.7)])
math(MUL + 1.2, (YG + YB) / 2 + 1.0, [("g", "i")], anchor="start")

# T below, averaged into T-bar
tokens(14.5, YTB - 1.1, 3, TXT_FILL, TXT_EDGE, vertical=False)
math(12.9, YTB, [("T", "i")], anchor="end")
box(25.0, YTB - 2.5, 8.0, 5.0, edge=ACCENT_EDGE, rx=0.8)
text(29.0, YTB, "mean", NAME)
arrow([(22.3, YTB), (25.0, YTB)])
arrow([(CAT, YTB - 2.5), (CAT, YG + 1.7)])
bar_symbol(CAT + 2.0, (YG + YTB) / 2 + 0.2, "T")

# ======================= legend =======================

LX, LY0, STEP = 122.0, 47.6, 4.3
items = [
    ("frozen", "Frozen, pretrained"),
    ("trained", "Trained"),
    ("new", "New in this work"),
    ("img", "Image tokens"),
    ("txt", "Text tokens"),
    ("train", "Used only in training"),
]
for i, (kind, label) in enumerate(items):
    y = LY0 + i * STEP
    if kind in ("frozen", "trained"):
        badge(LX + 2.3, y, kind, FROZEN_EDGE if kind == "frozen" else TRAINED_EDGE)
    elif kind == "new":
        box(LX, y - 1.5, 4.6, 3.0, fill=ACCENT, edge=ACCENT, rx=0.5)
    elif kind == "img":
        tokens(LX, y - 0.8, 3, IMG_FILL, IMG_EDGE, size=1.6, gap=0.3, vertical=False)
    elif kind == "txt":
        tokens(LX, y - 0.8, 3, TXT_FILL, TXT_EDGE, size=1.6, gap=0.3, vertical=False)
    else:
        arrow([(LX, y), (LX + 4.8, y)], MUTED, dash=DASH)
    text(LX + 6.8, y, label, LABEL, anchor="start")
y = LY0 + len(items) * STEP
for row in ([("add", "addition"), ("mul", "element-wise product")],
            [("cat", "concatenation"), ("sigma", "sigmoid")]):
    for k, (kind, label) in enumerate(row):
        op(LX + 2.3 + k * 22.5, y, kind)
        text(LX + 4.8 + k * 22.5, y, label, LABEL, anchor="start")
    y += STEP

# ======================= write =======================

markers = "".join(
    f'<marker id="{mid}" viewBox="0 0 10 10" refX="9.6" refY="5" markerUnits="userSpaceOnUse" '
    f'markerWidth="1.5" markerHeight="1.5" orient="auto"><path d="M0,0.8 L10,5 L0,9.2 Z" fill="{col}"/></marker>'
    for col, mid in MARKERS.items()
)
defs = (
    "<defs>"
    '<linearGradient id="floor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d5d9dd"/>'
    '<stop offset="1" stop-color="#a7adb3"/></linearGradient>'
    '<linearGradient id="cyl" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#a5352c"/>'
    '<stop offset="0.45" stop-color="#d8594d"/><stop offset="1" stop-color="#9c3129"/></linearGradient>'
    '<radialGradient id="sphere" cx="0.38" cy="0.35" r="0.7"><stop offset="0" stop-color="#f7e08c"/>'
    '<stop offset="1" stop-color="#c49b1e"/></radialGradient>'
    f"{markers}</defs>"
)
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}mm" height="{HEIGHT}mm" '
       f'viewBox="0 0 {WIDTH} {HEIGHT}">\n{defs}\n<rect width="{WIDTH}" height="{HEIGHT}" fill="#ffffff"/>\n'
       + "\n".join(parts) + "\n</svg>\n")
OUT.write_text(svg, encoding="utf-8")
print(f"wrote {OUT}")
