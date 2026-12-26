"""T2, Chapter 8, fig:eqs-fan-of-alpha. The curve for five values of the relative volatility."""

from _t2 import GREY, MOLECULES, STILL, WATER
from _t2_08 import SUGAR, curve, page, square, vapour, words

from chb.figlib import FULL, figure


@figure("t2-08-fan-of-alpha", size=(FULL, 3.45), kind="graph",
        alt="The square with five curves above the diagonal, for alpha 1.05, 1.5, 2.5, 5 and 10. The curve for 1.05 can hardly be "
            "told from the diagonal, and the curve for 10 bends far into the upper left corner.")
def views(c):
    page(c, FULL, 3.45)
    g = square(c, 1.5, 1.4, 6.4, alpha=None)
    for a, k in ((1.05, GREY), (1.5, WATER), (2.5, MOLECULES), (5, STILL), (10, SUGAR)):
        curve(c, g, a, colour=k, width=1.7)
    for i, (a, k) in enumerate(((10, SUGAR), (5, STILL), (2.5, MOLECULES), (1.5, WATER), (1.05, GREY))):
        c.segment((8.7, 6.3 - 0.8 * i), (9.3, 6.3 - 0.8 * i), color=k, width=1.8)
        words(c, 9.5, 6.3 - 0.8 * i, f"$\\alpha = {a}$: {100 * vapour(0.5, a):.0f} \\%", pos="right", colour=k)
    words(c, 8.6, 2.0, ["the vapour of half", "and half, computed"], pos="right", colour="mutedtext")
