"""P6, Chapter 2, fig:bol-summary. The chapter in one drawing: climb, pay, one share each time."""

from _p6_02 import ENERGY, FACTOR, FULL, MANY, STORE, arrow, box, exp, levels, many_bar, page, pl, words

from chb.figlib import figure


@figure("p6-02-summary-one-step-one-share", size=(FULL, 2.8), kind="map",
        alt="On the left a ladder with a molecule that climbs. In the middle a store whose ways shrink from 1 to "
            "x, x squared and x cubed. On the right a falling curve with the words cold and hot for a steep and a "
            "flat one.")
def f(c):
    page(c, FULL, 2.8)
    levels(c, 0.5, 2.4, 1.5, 1.3, range(4), (1, 0, 0, 0), r=0.13)
    for e in range(3):
        arrow(c, (2.1, 1.55 + 1.3 * e), (2.1, 2.75 + 1.3 * e), color=ENERGY)
    words(c, 1.45, 0.65, "takes energy")
    box(c, 3.6, 1.2, 8.1, 6.2, fill=STORE)
    words(c, 5.85, 5.85, "store", color=STORE)
    for i, s in enumerate(("1", "$x$", "$x^2$", "$x^3$")):
        h = 3.4 * 0.62**i
        many_bar(c, 3.95 + 1.02 * i, 1.5, 4.7 + 1.02 * i, 1.5 + h)
        words(c, 4.32 + 1.02 * i, 1.5 + h + 0.27, s, color=MANY)
    words(c, 5.85, 0.65, "keeps the share $x$ each time")
    f = pl.Frame(c, (0, 4), (0, 1), box=(9.3, 1.5, 12.9, 5.6))
    f.axes("", "", xticks=(), yticks=(), grid=False, over=0.2)
    f.curve(lambda e: exp(-1.9 * e), 0, 4, color=FACTOR, width=1.5)
    f.curve(lambda e: exp(-0.4 * e), 0, 4, color=FACTOR, width=1.5)
    words(c, *f(1.15, 0.36), "cold", color=FACTOR)
    words(c, *f(2.6, 0.55), "hot", color=FACTOR)
    words(c, 11.1, 0.65, "how fast: $kT$")
