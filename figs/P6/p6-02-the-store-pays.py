"""P6, Chapter 2, fig:bol-the-store-pays. The molecule climbs, and the ways of the store shrink."""

from _p6_02 import FULL, MANY, STORE, box, levels, many_bar, page, pile, words

from chb.figlib import figure


@figure("p6-02-the-store-pays", size=(FULL, 2.8), kind="drawing",
        alt="Four pictures from left to right. The molecule is on level 0, 1, 2 and 3 of its ladder. The store "
            "beside it has 8, 7, 6 and 5 packets. Under the pictures the bars for the ways of the store are 1, one "
            "half, one quarter and one eighth.")
def f(c):
    page(c, FULL, 2.8)
    for i in range(4):
        x = 0.35 + 3.35 * i
        levels(c, x, x + 0.8, 3.7, 0.72, range(4), [j == i for j in range(4)], r=0.13)
        box(c, x + 1.1, 3.55, x + 2.6, 6.3, fill=STORE)
        words(c, x + 1.85, 6.0, "store", color=STORE)
        pile(c, x + 1.85, 3.72, 8 - i, a=0.26)
        h = 2.0 * 0.5**i
        many_bar(c, x + 1.1, 0.95, x + 2.6, 0.95 + h, won=True)
        c.path([(x + 1.1, 0.95 + h), (x + 1.1, 2.95), (x + 2.6, 2.95), (x + 2.6, 0.95 + h)], color=MANY, dash="dashed", width=0.6)
        words(c, x + 1.85, 0.5, ("all its ways", "1/2", "1/4", "1/8")[i], color=MANY)
