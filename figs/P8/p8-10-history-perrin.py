"""P8, Chapter 10, fig:stl-history. Brown, Einstein, Perrin."""

import random

from _p8_10 import GOLD, GRAIN, OIL, T, WATER, crowd, grain, grains, page, tint, words

from chb.figlib import figure


@figure("p8-10-history-perrin", size=(5.3, 2.6), kind="story",
     alt="Three pictures in a row. A microscope with a trembling grain: Brown sees the dance in 1827. A sheet with a formula: Einstein computes it almost eighty years later. A stack of four layers with dots that get fewer upward: Perrin counts, in print 1909.")
def history_perrin(c):
    page(c, 5.3, 2.6)
    for x0 in (0.3, 4.65, 9.0):
        c.rounded_rect(x0, 0.4, x0 + 4.05, 6.2, 0.15, fill="white", color="muted", width=0.9)
    c.segment((1.3, 1.7), (3.2, 1.7), color="ink", width=2.2)
    c.path([(2.9, 1.7), (3.1, 2.6), (2.75, 3.5), (2.2, 3.85)], color="ink", width=2.2, smooth=True)
    c.polygon([(1.62, 2.75), (2.02, 2.75), (2.02, 4.7), (1.62, 4.7)], fill=tint("ink", 0.7), color="ink", width=1.0)
    c.segment((1.82, 3.7), (2.4, 3.75), color="ink", width=2.0)
    c.segment((1.35, 2.35), (2.95, 2.35), color="ink", width=1.6)
    grain(c, 1.82, 2.52, 0.09, GOLD)
    c.path([(3.3, 4.9), (3.45, 4.6), (3.3, 4.45), (3.6, 4.35), (3.5, 4.05), (3.75, 4.15), (3.85, 3.85)], color=GRAIN, width=1.0)
    grain(c, 3.85, 3.85, 0.1, GOLD)
    c.polygon([(5.3, 2.0), (8.0, 2.0), (8.0, 4.9), (5.3, 4.9)], fill=tint(OIL, 0.9), color="ink", width=0.9)
    c.text((6.65, 4.0), "$\\overline{x^2} = 2Dt$", pos="center", gap=0)
    c.text((6.65, 2.9), "$D = \\frac{k_\\mathrm{B}T}{3\\pi\\eta\\,d}$", pos="center", gap=0)
    rng = random.Random(4)
    for k, n in enumerate((24, 11, 6, 3)):
        y = 1.75 + 0.85 * k
        c.polygon([(9.7, y), (11.7, y), (12.3, y + 0.55), (10.3, y + 0.55)], fill=tint(WATER, 0.82), color=WATER, width=0.7)
        for u, v in crowd(rng, n, 0.06, 0.94, 0.12, 0.88, apart=0.09):
            c.circle((9.7 + 2.0 * u + 0.6 * v, y + 0.55 * v), 0.045, fill=GOLD, color=GOLD, width=0.3)
    for x, a, b in ((2.32, "Brown, 1827", "sees the dance"), (6.67, "Einstein, 78 years later", "computes it"), (11.02, "Perrin, in print 1909", "counts the grains")):
        words(c, x, 5.65, a)
        words(c, x, 0.95, b)
