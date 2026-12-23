"""A1, Chapter 10, fig:bee-eye. The error of a match by eye against the absorbance, and three pairs whose depths differ by 10 percent."""

import math

import numpy as np
from _a1_10 import ANALYTE, STRUT, W, halves, page, srgb, yaxis

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"
STEP = -math.log10(0.95)
assert f"{STEP:.3f}" == "0.022" and round(100 * STEP / 1) == 2 and round(100 * STEP / 0.1) == 22
PAIRS = (0.1, 0.6, 1.4)
TINT = (0.35, 0.6, 1.0)                              # brown: how much of the absorbance red, green and blue light have


@figure("a1-10-eye-says-equal", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="A curve of the error in percent against the absorbance. It falls from more than 30 percent at 0.07 through 22 at 0.1 and 4 at 0.6 to 2 at 1.4. Above it three round "
            "fields at 0.1, 0.6 and 1.4 whose halves differ by 10 percent in depth. The border shows in the darker ones and not in the pale one.")
def eye(c):
    page(c, FULL, 3.4)
    f = ph.Frame(c, (0, 1.6), (0, 30), box=(1.35, 1.35, W - 0.3, 5.2))
    f.axes("", "", "", "", xticks=(0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4, 1.6), xticklabels=("0", "0.2", "0.4", "0.6", "0.8", "1.0", "1.2", "1.4", "1.6"),
           yticks=(0, 10, 20, 30), yticklabels=("0", "10", "20", "30"), grid=True)
    a = np.linspace(100 * STEP / 30, 1.6, 300)
    f.curve((a, 100 * STEP / a), color=ANALYTE, width=2.2)
    for p in PAIRS:
        x, y = f(p, 100 * STEP / p)
        c.circle((x, y), 0.1, fill=ANALYTE, color=None)
        c.segment((x, y + 0.15), (x, 6.4), color="muted", width=0.7, dash="dashed")
        halves(c, x, 7.3, 0.85, srgb(10 ** (-k * p) for k in TINT), srgb(10 ** (-k * p * 1.1) for k in TINT))
        c.text((x + 0.2, y + 0.32), STRUT + f"{100 * STEP / p:.1f}".replace(".0", "") + r"\,\%", pos="right", color=ANALYTE)
    c.text((W - 0.3, 0.35), STRUT + "absorbance of the known glass", pos="left", color="mutedtext")
    yaxis(c, "depth error, percent", 5.65, x=2.3)
