"""P6, Chapter 2, fig:bol-not-at-rest. A crowd at rest and one that is lifted by light. All numbers are invented."""

from _p6_02 import ENERGY, FULL, GREY, WAY, arrow, math, page, rect, words

from chb.figlib import figure


@figure("p6-02-not-at-rest", size=(FULL, 2.7), kind="drawing",
        alt="Two ladders with three levels. On the left the bars are 100, 50 and 25. On the right a wavy arrow of "
            "light goes from the lowest to the highest level, and the bars are 100, 20 and 30. The word invented "
            "stands beside them.")
def f(c):
    page(c, FULL, 2.7)
    for x, values, s in ((0.8, (100, 50, 25), "at rest"), (7.6, (100, 20, 30), "in the light of a lamp")):
        for e, v in enumerate(values):
            y = 1.3 + 1.55 * e
            c.segment((x, y), (x + 4.4, y), width=1.0)
            rect(c, x + 0.9, y + 0.06, x + 0.9 + 0.033 * v, y + 0.5, color=WAY, fill=WAY, k=0.6, width=0.7)
            words(c, x + 1.05 + 0.033 * v, y + 0.28, str(v), pos="right", color=WAY)
        words(c, x + 2.2, 0.55, s)
    wave = [(8.05 + 0.13 * math.sin(9 * t), 1.35 + 2.85 * t) for t in [i / 80 for i in range(81)]]
    c.path(wave, color=ENERGY, width=1.2)
    arrow(c, wave[-1], (8.05, 4.4), color=ENERGY)
    words(c, 6.6, 6.35, "invented numbers", color=GREY)
