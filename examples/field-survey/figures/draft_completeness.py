"""A first draft of Figure 3 with common problems, kept to show the review step.

Do not reuse this figure. Run from this folder: python draft_completeness.py
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).parent
MM = 1 / 25.4

# Values typed by hand from results/metrics.csv (one of them is mistyped on purpose).
batches = ["A", "B", "C", "D"]
rates = [0.950, 0.878, 0.970, 0.863]

plt.rcParams.update({"font.size": 5, "font.family": "DejaVu Sans"})
fig, ax = plt.subplots(figsize=(150 * MM, 52 * MM))
colors = ["#2ca02c" if r >= 0.9 else "#d62728" for r in rates]
bars = ax.bar(batches, rates, color=colors)
ax.set_ylim(0.8, 1.0)
ax.axhline(0.9, color="#555555", linestyle="--", linewidth=0.8, label="Target")
for bar, r in zip(bars, rates):
    ax.text(bar.get_x() + bar.get_width() / 2, r + 0.003, f"{r:.3f}", ha="center")
ax.legend(loc="upper left")
ax.set_title("Data quality")
fig.tight_layout()
fig.savefig(HERE / "draft-fig3.png", dpi=300)
fig.savefig(HERE / "draft-fig3.svg")
