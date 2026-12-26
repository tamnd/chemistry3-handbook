"""P6, Chapter 12, fig:ups-law-one-many. What the second law says for one pull and for the mean of many."""

from _p6_12 import BACK, ENERGY, FACTOR, FULL, MANY, MARK, SMALL, WAY, arrow, hatch, page, rect, tint, words

from chb.figlib import figure


@figure("p6-12-law-for-one-and-for-many", size=(FULL, 2.6), kind="drawing",
        alt="Two lines of the work with a mark at the free energy. For one pull, dots lie on both sides of the mark, and fewer the "
        "farther below; the price is e to the minus z. For the mean of many, one large dot lies above the mark, and the side "
        "below is crossed out.")
def f(c):
    page(c, FULL, 2.6)
    for y, s in ((4.6, "one pull"), (1.7, "the mean of many")):
        words(c, 0.3, y + 1.35, s, pos="right")
        arrow(c, (0.6, y), (12.9, y))
        c.segment((5.6, y - 0.25), (5.6, y + 0.75), color=FACTOR, width=2.0)
        words(c, 5.6, y - 0.55, "$\\Delta A$", color=FACTOR)
        words(c, 12.9, y - 0.4, "work", pos="left", size=SMALL)
    for x in (3.3, 4.4, 4.9, 5.3, 6.1, 6.5, 6.8, 7.2, 7.5, 7.7, 8.1, 8.5, 9.0, 9.7, 10.6):
        c.circle((x, 4.6), 0.11, color=WAY, fill=tint(WAY, 0.3), width=0.8, layer=MARK)
    words(c, 4.9, 5.35, "allowed, but rare: at most $\\mathrm{e}^{-z}$", pos="left", size=SMALL, color=ENERGY)
    rect(c, 0.6, 1.45, 5.6, 1.95, color=None, fill=ENERGY, k=0.8, layer=BACK)
    hatch(c, 0.6, 1.45, 5.6, 1.95, color=ENERGY)
    words(c, 5.2, 2.35, "forbidden", pos="left", size=SMALL, color=ENERGY)
    c.circle((7.4, 1.7), 0.2, color=WAY, fill=tint(WAY, 0.3), width=1.2, layer=MARK)
    c.segment((5.65, 2.2), (7.35, 2.2), color=MANY, width=1.4)
    words(c, 7.6, 2.3, "waste, never below zero", pos="right", size=SMALL, color=MANY)
