"""B3, Chapter 2, fig:dhm-magnesium. Two lines of phosphates with a loose cloud of single ions, and with a few ions of two charges close to the phosphates."""

import math

import numpy as np
from _b3 import page
from _b3_01 import panel, words
from _b3_02 import ion, minus_line
from chb.figlib import FULL, figure


@figure("b3-02-magnesium-sits-closer", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Left, a line of minus signs with sixteen ions of one charge, spread loosely above and below it. Right, the same line with six ions of two charges, each close to the line and between two minus signs, and a few single ions further away.")
def magnesium(c):
    page(c, FULL, 2.2)
    y, rng = 2.95, np.random.default_rng(3)
    for x0, title in ((0.1, "single ions: a loose cloud"), (6.85, "ions with two charges: close and few")):
        panel(c, x0, 0.95, x0 + 6.5, 5.0, pale=0.98)
        words(c, x0 + 3.25, 0.5, title)
        minus_line(c, x0 + 0.25, x0 + 6.25, y, 0.6)
    done = []
    while len(done) < 16:
        a, b = rng.uniform(0.4, 6.1), rng.uniform(0.4, 1.8)
        s = 1 if len(done) % 2 else -1
        if rng.uniform() < math.exp(-b / 1.2) and all(math.hypot(a - p, s * b - q) > 0.45 for p, q in done):
            done.append((a, s * b))
            ion(c, 0.1 + a, y + s * b, "+", 0.14)
    for k, s in ((0, 1), (2, -1), (3, 1), (5, -1), (6, 1), (8, -1)):
        ion(c, 6.85 + 0.25 + 0.6 * (k + 1), y + s * 0.34, "2+", 0.21)
    for a, b in ((0.9, -1.4), (2.6, 1.3), (4.4, -1.6), (5.6, 1.5)):
        ion(c, 6.85 + a, y + b, "+", 0.14)
