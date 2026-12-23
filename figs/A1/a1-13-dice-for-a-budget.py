"""A1, Chapter 13, fig:ubg-dice. A thousand analyses with four errors that know nothing of each other."""

import math

import numpy as np
from _a1_13 import ANALYTE, SOURCES, STRUT, TOTAL, W, graph, page, tint
from chb.figlib import FULL, figure

H, STEP = 2.75, 0.2
_rng = np.random.default_rng(13)
for _n in (10, 100, 1000):                       # the text has the third throw of this row
    SUMS = sum(_rng.normal(0, u, _n) for _, u, _ in SOURCES)
assert (f"{SUMS.std(ddof=1):.2f}", int((abs(SUMS) < 2 * TOTAL).sum()), int((abs(SUMS) > 1.4).sum())) == ("0.77", 961, 67)


@figure("a1-13-dice-for-a-budget", size=(FULL, H), aspect="auto", kind="graph",
        alt="A heap of a thousand results between minus 2.6 and plus 2.6 percent, highest at zero, with a bell curve that follows it. Two dashed lines stand at minus 1.4 and plus 1.4, and few results lie outside them.")
def dice(c):
    page(c, FULL, H)
    edges = np.arange(-3, 3 + STEP / 2, STEP)
    count, _ = np.histogram(SUMS, edges)
    assert count.sum() == 1000
    f = graph(c, (-3, 3), (0, 125), (1.3, 1.2, W - 0.2, 6.0), "error of the result, in percent", "analyses in each step", range(-3, 4), range(0, 121, 40))
    for a, n in zip(edges, count, strict=False):
        if n:
            c.polygon([f(a, 0), f(a + STEP, 0), f(a + STEP, n), f(a, n)], fill=tint(ANALYTE, 0.7), color=ANALYTE, width=0.6)
    f.curve(lambda x: 1000 * STEP * math.exp(-x * x / 2 / TOTAL**2) / TOTAL / math.sqrt(2 * math.pi), -3, 3, color="ink", width=1.9)
    for s, pos in ((-1.4, "left"), (1.4, "right")):
        c.segment(f(s, 0), f(s, 95), color="#BE123C", width=1.3, dash="dashed")
        c.text(f(s, 88), f"${s:+.1f}$", pos=pos, color="#BE123C")
    c.text(f(2.95, 112), STRUT + "67 of 1,000 lie outside", pos="left", color="#BE123C")
