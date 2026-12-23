"""E1, Chapter 10, fig:glu-solution-line-or-area. The part of the layer that carries, in peel and in shear."""

from _e1_10 import area, page, tint, words

from chb.figlib import FULL, MAIN, figure

LOAD = "#B91C1C"


@figure("e1-10-solution-line-or-area", size=(FULL, 1.9), kind="drawing",
        alt="Two strips from above, 5 cm long. Left, peel: only a thin line at the right end is dark, 0.7 mm wide. Right, shear: the whole strip is dark.")
def strips(c):
    page(c, FULL, 1.9)
    k = 1.1                                                       # cm in the picture for 1 cm of the strip
    for x, peel in ((0.35, True), (7.7, False)):
        y0, y1 = 1.55, 1.55 + 2 * k
        area(c, [(x, y0), (x + 5 * k, y0), (x + 5 * k, y1), (x, y1)], tint("#FDE68A", 0.4) if peel else LOAD, "ink", 0.9)
        if peel:
            area(c, [(x + (5 - 0.07) * k, y0), (x + 5 * k, y0), (x + 5 * k, y1), (x + (5 - 0.07) * k, y1)], LOAD, None, layer=MAIN)
        for a, b in ((x, x + 5 * k), (x + 5 * k, x)):
            c.arrow(((a + b) / 2, 1.2), (b, 1.2), color="muted", width=0.9)
        words(c, x + 2.5 * k, 0.75, "5 cm")
        words(c, x + 2.5 * k, 4.25, "peel: a stripe of 0.7 mm" if peel else "shear: all 50 mm")
