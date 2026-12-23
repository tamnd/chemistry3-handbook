"""A1, Chapter 1, fig:qst-scoop-again. Two hundred scoops for each of three sizes. Simulated, fixed start."""

import math

import numpy as np
from _a1 import ANALYTE, STRUT, TITRANT, page, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

P, SIZES, GAMES = 0.2, (20, 100, 500), 200
RNG = np.random.default_rng(20)
SHARES = [RNG.binomial(n, P, GAMES) / n * 100 for n in SIZES]
LAW = [100 * math.sqrt(P * (1 - P) / n) for n in SIZES]
assert [round(s, 1) for s in LAW] == [8.9, 4.0, 1.8]
assert all(abs(np.std(s) - law) < 0.15 * law for s, law in zip(SHARES, LAW, strict=True)), [np.std(s) for s in SHARES]


@figure("a1-01-scoop-again", size=(FULL, 2.45), aspect="auto", kind="graph",
        alt="Three clouds of 200 points each, for scoops of 20, 100 and 500 beans. All three lie round the dashed line at 20 percent. The cloud for 20 beans "
            "goes from 0 to more than 40 percent, the one for 100 beans from about 10 to 30, and the one for 500 beans from about 15 to 25.")
def again(c):
    page(c, FULL, 2.45)
    f = ph.Frame(c, (0, 3), (0, 50), box=(1.0, 1.05, 13.1, 5.6))
    c.text((1.2, 5.85), STRUT + "dark beans in a scoop, \\%", pos="right", color="mutedtext")
    f.axes("", "", "", "", xticks=(), yticks=(0, 10, 20, 30, 40), grid=False)
    for k, (n, shares, law) in enumerate(zip(SIZES, SHARES, LAW, strict=True)):
        x0, x1 = f(k + 0.06, 0)[0], f(k + 0.76, 0)[0]
        lo, hi = f(0, 20 - law)[1], f(0, 20 + law)[1]
        c.polygon([(x0, lo), (x1, lo), (x1, hi), (x0, hi)], fill=tint(TITRANT, 0.85), color=None, layer=0)
        for i, s in enumerate(shares):
            c.circle((x0 + 0.06 + (x1 - x0 - 0.12) * i / (GAMES - 1), f(0, s)[1]), 0.045, n=8, fill=ANALYTE, color=None)
        c.text((x1 + 0.08, (lo + hi) / 2 + 0.3), STRUT + rf"$\pm {law:.1f}$", pos="right", color=TITRANT)
        c.text(((x0 + x1) / 2, 0.7), STRUT + f"scoops of {n} beans")
    c.segment(f(0, 20), f(3, 20), color="ink", width=1.0, dash="dashed")
    c.text((7.05, 0.2), STRUT + "scoop 1 to scoop 200, for each size", color="mutedtext")
