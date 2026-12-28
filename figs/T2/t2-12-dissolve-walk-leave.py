"""T2, Chapter 12, fig:mbr-dissolve-walk-leave. The solution-diffusion model: dissolve, walk, leave."""

from _t2 import BACK, STILL, WATER, page, tint, words
from _t2_12 import drop, fluid, ion, scatter

from chb.figlib import FULL, figure


@figure("t2-12-dissolve-walk-leave", size=(FULL, 2.8), kind="drawing",
        alt="A skin between sea water on the left and fresh water on the right. In the skin there are more water particles on the "
            "left side than on the right, and an arrow shows the walk to the right. Salt particles stay in the sea water.")
def views(c):
    page(c, FULL, 2.8)
    fluid(c, 0.5, 1.5, 4.6, 5.6, 0.85)
    fluid(c, 8.9, 1.5, 13.0, 5.6, 0.92)
    c.polygon([(4.6, 1.5), (8.9, 1.5), (8.9, 5.6), (4.6, 5.6)], fill=tint(STILL, 0.78), color=STILL, width=1.0, layer=BACK)
    for p in scatter(11, 0.7, 1.7, 4.4, 5.4, 60, 0.33):
        drop(c, *p)
    for p in ((1.2, 2.2), (2.4, 2.9), (3.9, 2.3), (1.4, 3.9), (3.2, 4.2), (4.2, 4.9), (2.2, 5.1), (3.6, 3.4)):
        ion(c, *p, r=0.17)
    for p in scatter(12, 9.1, 1.7, 12.8, 5.4, 60, 0.33):
        drop(c, *p)
    walkers = [(x, y) for x, n, s in ((5.0, 6, 0.2), (5.7, 5, 0.45), (6.4, 4, 0.3), (7.1, 3, 0.7), (7.8, 2, 0.6), (8.45, 1, 1.9)) for y in [1.9 + s + (3.4 / n) * i for i in range(n)]]
    for x, y in walkers:
        drop(c, x, y)
    c.arrow((5.3, 5.95), (8.3, 5.95), color=WATER, width=1.8)
    words(c, 6.8, 6.35, "2. walk down the slope", colour=WATER)
    words(c, 3.9, 6.35, "1. dissolve", pos="left", colour=WATER)
    words(c, 9.7, 6.35, "3. leave", pos="right", colour=WATER)
    words(c, 2.5, 1.05, "sea water, high pressure")
    words(c, 6.75, 1.05, "the skin", colour=STILL)
    words(c, 11.0, 1.05, "fresh water")
    words(c, 6.75, 0.45, "more water in the skin on the left than on the right", colour="mutedtext")
