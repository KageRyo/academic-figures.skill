"""Figure 3 (thesis, 150 mm wide) and Figure 4 (16:9 slide) from results/metrics.csv.

Run from this folder: python plot_completeness.py
"""

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).parent
SOURCE = HERE.parent / "inputs" / "results" / "metrics.csv"
MM = 1 / 25.4
BAR = "#8c96a3"
INK = "#222222"


def load():
    with open(SOURCE, newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["percent"] = float(r["completeness_rate"]) * 100
        r["label"] = f'{r["percent"]:.1f}% ({r["complete_records"]}/{r["input_records"]})'
    return rows


def style(ax):
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_linewidth(0.6)
        ax.spines[side].set_color("#555555")
    ax.tick_params(colors=INK, width=0.6)


def thesis_figure(rows):
    plt.rcParams.update({"font.size": 8, "font.family": "DejaVu Sans"})
    fig, ax = plt.subplots(figsize=(150 * MM, 52 * MM))
    batches = [r["batch"] for r in rows]
    ax.barh(batches, [r["percent"] for r in rows], color=BAR, height=0.6)
    ax.invert_yaxis()
    ax.set_xlim(0, 100)
    ax.set_xlabel("Completeness rate (%)")
    ax.set_ylabel("Batch")
    for i, r in enumerate(rows):
        ax.text(102, i, r["label"], va="center", ha="left", color=INK, clip_on=False)
    style(ax)
    fig.subplots_adjust(left=0.08, right=0.78, bottom=0.24, top=0.96)
    save(fig, "fig3-completeness")


def slide_figure(rows):
    plt.rcParams.update({"font.size": 20, "font.family": "DejaVu Sans"})
    fig = plt.figure(figsize=(338.67 * MM, 190.5 * MM))
    fig.text(0.06, 0.9, "Completeness rate by survey batch", fontsize=32, weight="bold", color=INK)
    fig.text(0.06, 0.82, "Completeness rate = records that pass the field check ÷ all input records in the batch",
             fontsize=18, color="#444444")
    ax = fig.add_axes([0.1, 0.17, 0.5, 0.56])
    batches = [r["batch"] for r in rows]
    ax.barh(batches, [r["percent"] for r in rows], color=BAR, height=0.6)
    ax.invert_yaxis()
    ax.set_xlim(0, 100)
    ax.set_xlabel("Completeness rate (%)")
    ax.set_ylabel("Batch")
    best = max(rows, key=lambda r: r["percent"])
    worst = min(rows, key=lambda r: r["percent"])
    for i, r in enumerate(rows):
        note = "  highest" if r is best else "  lowest" if r is worst else ""
        weight = "bold" if note else "normal"
        ax.text(102, i, r["label"] + note, va="center", ha="left", color=INK, weight=weight, clip_on=False)
    style(ax)
    fig.text(0.06, 0.04, "Field list used for these results is unconfirmed (see the open item in the thesis).",
             fontsize=14, color="#555555")
    save(fig, "fig4-slide")


def save(fig, name):
    fig.savefig(HERE / f"{name}.svg")
    fig.savefig(HERE / f"{name}.png", dpi=300)
    plt.close(fig)


if __name__ == "__main__":
    data = load()
    thesis_figure(data)
    slide_figure(data)
