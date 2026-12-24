"""T1, Chapter 12, summary. Four questions for any plant, any machine and any offer."""

from _t1 import dotted_box, page
from _t1_12 import GAS, GREY, PLANT, best, coin, costs, dot, house, panel, person, purse, rect, tint, words, works

from chb.figlib import FULL, figure

H = 3.6


@figure("t1-12-summary-four-questions", size=(FULL, H), kind="drawing",
        alt="Four panels. Once, or again and again: one large purse, and a small one with a row of coins. How large: a small tank and a large one. How much is best: a curve with its lowest point marked. Who pays: a plant with a dotted line round it, and a house with a person outside the line.")
def way(c):
    page(c, FULL, H)
    spots = [(0.1, 4.65), (6.8, 4.65), (0.1, 0.1), (6.8, 0.1)]
    for (x, y), title in zip(spots, ("once, or again and again?", "how large?", "how much is best?", "who pays?"), strict=True):
        panel(c, x, y, x + 6.5, y + 4.35, title)
    purse(c, 1.6, 6.45, 1.2, PLANT)
    purse(c, 3.75, 6.3, 0.7, GAS)
    for k in range(5):
        coin(c, 4.65 + 0.38 * k, 6.2, 0.16)
    for x, s in ((8.3, 0.95), (10.4, 1.9)):
        rect(c, x, 5.2, x + s, 5.2 + 1.25 * s, colour=PLANT, fill=tint(PLANT, 0.7))
    c.segment((7.6, 5.2), (12.6, 5.2), color=GREY, width=1.0)

    def at(a):
        return 1.0 + 0.085 * a, 0.75 + 0.27 * (sum(costs(a / 100)) - 6.2)

    c.path([(0.8, 3.45), (0.8, 0.6), (6.3, 0.6)], color=GREY, width=1.0)
    c.path([at(a / 2) for a in range(17, 121)], color="ink", width=2.0)
    dot(c, at(100 * best()), r=0.13)
    works(c, 7.35, 0.8, 0.95)
    dotted_box(c, 7.1, 0.45, 10.45, 3.2)
    house(c, 11.4, 0.8, 0.85)
    person(c, 12.5, 0.8, 1.0)
