"""P3, Chapter 7, fig:pot-add-in-one-ratio. A mixture built from drops that all have the composition of the end."""

import math

from _p3 import page
from _p3_07 import ALCOHOL, GIBBS, WATER, cup, fluid, tint, words

from chb.figlib import FULL, MARK, figure

COLOURS = "real"
SHARE = 3                                                     # three parts of A for one part of B
AMOUNT = (0, 1, 2, 4)                                         # mol in the glass, in steps of the drawing


@figure("p3-07-add-in-one-ratio", size=(FULL, 2.6), kind="drawing",
        alt="Four equal glasses, the first one empty, the others with 1, 2 and 4 mol of mixture. A drop with three small "
            "blue dots and one brown dot falls into each. Under each glass stands the same pair of prices, and the Gibbs "
            "energy is 0, 1, 2 and 4 times the bracket.")
def ratio(c):
    page(c, FULL, 2.6)
    for k, n in enumerate(AMOUNT):
        x = 1.75 + 3.32 * k
        y0, w = 1.55, 1.0
        if n:
            fluid(c, x - w, y0, x + w, y0 + 0.62 * n, "#5F6B78", 0.75)
            for i in range(n):
                for j in range(4):
                    q = (x - 0.72 + 0.48 * j + 0.1 * (i % 2), y0 + 0.31 + 0.62 * i)
                    col = ALCOHOL if j == (i * 2 + 1) % 4 else WATER
                    c.circle(q, 0.13, fill=tint(col, 0.35), color=col, width=0.6, layer=MARK)
        cup(c, x - w, y0, x + w, y0 + 2.9, 0.06)
        top = y0 + 3.75                                        # the drop
        arc = [math.radians(a) for a in range(145, 396, 10)]
        c.path([(x, top + 0.85)] + [(x + 0.42 * math.cos(a), top + 0.42 * math.sin(a)) for a in arc], closed=True, color="#5F6B78",
               width=0.7, fill=tint("#5F6B78", 0.75))
        for j, (dx, dy) in enumerate(((-0.17, 0.12), (0.17, 0.12), (-0.17, -0.17), (0.17, -0.17))):
            col = ALCOHOL if j == 3 else WATER
            c.circle((x + dx, top + dy), 0.13, fill=tint(col, 0.35), color=col, width=0.6, layer=MARK)
        c.text((x, 0.95), "$G = 0$" if n == 0 else f"$G = {n}\\,\\mathrm{{mol}}\\,\\times$", color=GIBBS)
        if n:
            c.text((x, 0.4), "$(x_\\mathrm{A}\\mu_\\mathrm{A} + x_\\mathrm{B}\\mu_\\mathrm{B})$", color=GIBBS)
        else:
            words(c, (x, 0.4), "empty", color="mutedtext")
