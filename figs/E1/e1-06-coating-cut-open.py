"""E1, Chapter 6, fig:pan-coating-cut. The layers of a coated pan, after the patent of Tannenbaum, 1993. Not to scale."""

import random

from _e1 import page
from _e1_06 import STEEL, tint

from chb.figlib import FILL, FULL, MARK, figure

FLUOR, HOLDER = "#5A9A12", "#B45309"


@figure("e1-06-coating-cut-open", size=(0.95 * FULL, 2.1), kind="drawing",
        alt="A cut through a coated pan with four layers. At the bottom thick grey metal with a rough upper edge. On it a base layer that fills the pits, "
            "drawn as a mixture of brown and green dots. Then a layer in the middle, and at the top a thin smooth layer, all green.")
def cut(c):
    page(c, 0.95 * FULL, 2.1)
    x0, x1, n = 0.1, 6.6, 46
    rng = random.Random(8)
    edge = [(x0 + (x1 - x0) * k / n, 2.0 + (1 if k % 2 else -1) * rng.uniform(0.05, 0.26)) for k in range(n + 1)]
    c.path([(x0, 0.2), *edge, (x1, 0.2)], closed=True, color=None, fill=tint(STEEL, 0.5), layer=FILL)
    c.path([*edge, (x1, 3.0), (x0, 3.0)], closed=True, color=None, fill=tint(HOLDER, 0.75), layer=FILL)
    c.path(edge, color=STEEL, width=1.0, layer=FILL)
    for y0, y1, share in ((3.0, 3.9, 0.62), (3.9, 4.6, 0.3)):
        c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=None, fill=tint(FLUOR, share), layer=FILL)
        c.segment((x0, y0), (x1, y0), color="mutedtext", width=0.6, layer=FILL)
    for i in range(34):
        for j in range(5):
            p = (x0 + 0.1 + 0.19 * i + rng.uniform(-0.05, 0.05), 2.36 + 0.14 * j)
            if p[0] < x1 - 0.06 and p[1] < 2.95:
                green = rng.random() < 0.2 + 0.16 * j
                c.circle(p, 0.05, fill=FLUOR if green else HOLDER, color=None, layer=MARK)
    for y, a, b in ((4.25, "the smooth top, with fluorine", ""), (3.45, "a layer in the middle", ""), (2.72, "the base layer: one polymer that", "holds on metal, one with fluorine"),
                    (1.1, "metal, made rough", "")):
        c.segment((x1 + 0.05, y), (x1 + 0.4, y), color="mutedtext", width=0.8)
        c.text((x1 + 0.5, y), a, pos="right", gap=0)
        if b:
            c.text((x1 + 0.5, y - 0.45), b, pos="right", gap=0)
