"""Plot the contour density W(x) of Theorem 3.1 from its Taylor series (figure only; not a certificate).

Run from this folder:  python make_figure.py   (needs numpy, scipy, matplotlib)
Writes ../contour-density.pdf.
"""
from math import factorial, pi
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.special import zeta

matplotlib.rcParams["pdf.fonttype"] = 42
matplotlib.rcParams["svg.hashsalt"] = "ds-horizon"
x = np.linspace(0, 1.55, 800)
w = np.full_like(x, 12.0)
for j in range(1, 45):
    w += (2 * (-1) ** j * (2 * pi) ** (2 * j) * zeta(2 * j, 1)
          / (factorial(2 * j) * zeta(2 * j + 1, 1))) * x ** (2 * j - 1)
fig, ax = plt.subplots(figsize=(6.7, 2.75), layout="constrained")
ax.axhline(0, color="#635c56", lw=0.85)
ax.plot(x, w, color="#5d4477", lw=2.1)
ax.fill_between(x, w, 0, where=(w < 0), color="#d88057", alpha=.32)
ax.plot([0.29, 0.68], [-3.4, -3.4], color="#30263B", lw=3, solid_capstyle="butt")
ax.text(0.485, -4.3, "certified W < -0.44", ha="center", va="top", fontsize=8, color="#30263B")
ax.set(xlabel="Level coordinate  x = n/m", ylabel="Contour density  W(x)", xlim=(0, 1.55), ylim=(-5.2, 12.8))
ax.spines[["top", "right"]].set_visible(False)
ax.grid(axis="y", alpha=.2)
fig.savefig(Path(__file__).resolve().parent.parent / "contour-density.pdf", metadata={"CreationDate": None, "ModDate": None, "Producer": None, "Creator": None})
