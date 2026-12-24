"""B1, Chapter 5, fig:fld-summary. The chapter on one card: letters, two sums, the way down, melting."""

import numpy as np
from _b1 import OILY, PROTEIN, STRUT, page, tint
from _b1_03 import bar
from _b1_05 import COLD, HOT, SMALL, ball, beads, share
from chb.figlib import FULL, figure


@figure("b1-05-summary-folding", size=(FULL, 2.3), kind="drawing",
        alt="Four small pictures in a row. One: a row of beads with an arrow to a folded ball. Two: a long bar up, a long bar down that is nearly as long, and a tiny bar down for the rest. Three: a funnel with ways that lead to its floor. "
            "Four: a steep curve from folded to open, with a mark at the melting temperature.")
def draw(c):
    page(c, FULL, 2.3)
    xs = (1.75, 5.05, 8.4, 11.75)
    for x in (3.4, 6.7, 10.05):
        c.segment((x, 0.3), (x, 5.6), color="light", width=0.9)
    # letters choose a shape
    x = xs[0]
    beads(c, [(x - 1.35 + 0.34 * k, 4.75 + 0.1 * (-1) ** k) for k in range(9)], SMALL[:9], r=0.14, width=1.4, bridges=())
    c.arrow((x, 4.4), (x, 3.75), color="ink", width=1.0)
    ball(c, x, 2.65, 0.4, r=0.145)
    # two large sums and the rest
    x, y = xs[1], 3.1
    for k, (value, colour) in enumerate(((710, COLD), (-690, OILY), (-42, PROTEIN))):
        h = 1.85 * value / 710
        bar(c, x - 1.2 + 0.85 * k, min(y, y + h), 0.65, abs(h), color=colour, fill=tint(colour, 0.5))
    c.segment((x - 1.4, y), (x + 1.4, y), color="ink", width=1.0)
    c.text((x + 0.82, y + 0.1), STRUT + "the rest", pos="above", color=PROTEIN, gap=2)
    # downhill
    x = xs[2]
    u = np.linspace(0, 1, 40)
    left = [(x - 0.12 - 1.2 * (1 - v) ** 1.7, 5.0 - 3.6 * v) for v in u]
    right = [(2 * x - a, b) for a, b in left]
    c.polygon(left + right[::-1], fill=tint(PROTEIN, 0.85), color=None)
    c.path(left, color=PROTEIN, width=1.6)
    c.path(right, color=PROTEIN, width=1.6)
    for s in (-0.8, -0.1, 0.65):
        c.path([(x + s * (1 - v) ** 1.7 + 0.14 * np.sin(7 * v + 5 * s) * (1 - v), 4.9 - 3.35 * v) for v in u], color="ink", width=1.0, arrow="->")
    # heat opens the chain
    x, y = xs[3], 1.35
    c.path([(x - 1.3, 4.9), (x - 1.3, y), (x + 1.4, y)], color="ink", width=1.0)
    t = np.linspace(315, 355, 121)
    c.path([(x - 1.3 + 2.6 * (v - 315) / 40, y + 3.2 * share(v)) for v in t], color=PROTEIN, width=2.0)
    c.segment((x, y), (x, y + 1.6), color="muted", width=0.8, dash="dashed")
    c.circle((x, y + 1.6), 0.1, n=24, fill=PROTEIN, color=None)
    c.text((x + 0.1, y + 1.45), STRUT + r"$T_\mathrm{m}$", pos="right", gap=4)
    c.text((x + 1.35, y + 3.45), STRUT + "open", pos="left", color=HOT, gap=0)
    c.text((x - 1.2, y + 0.62), STRUT + "folded", pos="right", color=COLD, gap=0)
    for x, words in zip(xs, ("letters choose", "a small balance", "downhill", "heat opens it")):
        c.text((x, 0.6), STRUT + words)
