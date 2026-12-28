"""T2, Chapter 9, fig:dst-crude-oil-tower. The first tower of a refinery, as an idea."""

from _t2_09 import FEED, FULL, GREY, HEAT, LIQUID, VAPOUR, page, tower, words

from chb.figlib import figure

OUT = (("kerosene", 1), ("light gas oil", 4), ("heavy gas oil", 7))


@figure("t2-09-crude-oil-tower", size=(FULL, 3.4), kind="drawing",
        alt="A tall tower. Hot oil enters near the bottom on the left. Naphtha leaves at the top on the right, below it kerosene, light gas oil and "
            "heavy gas oil leave at the side, and the residue leaves at the bottom. At the left an arrow shows that it is cold at the top and "
            "hot at the bottom.")
def views(c):
    page(c, FULL, 3.4)
    x, y, w, h, n = 5.2, 1.5, 1.7, 5.5, 11
    v = tower(c, x, y, w, h, n, vapours=False, drop=False)
    c.path([(x + w / 2, y + h + 0.34), (x + w / 2, 7.8), (9.0, 7.8)], color=VAPOUR, width=1.8, arrow="->")
    words(c, 9.2, 7.8, "naphtha", pos="right", colour=VAPOUR)
    for name, i in OUT:
        c.arrow((x + w - 0.1, v[i] + 0.08), (9.0, v[i] + 0.08), color=LIQUID, width=1.6)
        words(c, 9.2, v[i] + 0.08, name, pos="right", colour=LIQUID)
    c.path([(x + w / 2, y - 0.34), (x + w / 2, 0.7), (9.0, 0.7)], color=LIQUID, width=1.8, arrow="->")
    words(c, 9.2, 0.7, "residue", pos="right", colour=LIQUID)
    c.arrow((3.6, v[9] + 0.3), (x + 0.2, v[9] + 0.3), color=FEED, width=2.2)
    words(c, 3.4, v[9] + 0.3, "hot oil", pos="left", colour=FEED)
    c.arrow((12.9, 1.2), (12.9, 7.3), color=GREY, width=1.0)
    words(c, 12.75, 1.7, ["boils", "high"], pos="left", colour=GREY)
    words(c, 12.75, 6.8, ["boils", "low"], pos="left", colour=GREY)
    words(c, 4.9, 6.6, "cold", pos="left", colour=GREY)
    words(c, 4.9, 1.3, "hot", pos="left", colour=HEAT)
