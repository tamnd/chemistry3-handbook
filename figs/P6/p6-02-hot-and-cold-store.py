"""P6, Chapter 2, fig:bol-hot-and-cold. The same packet, paid by a cold and by a hot store."""

from _p6_02 import FULL, MANY, STORE, arrow, box, many_bar, packet, page, words

from chb.figlib import figure


@figure("p6-02-hot-and-cold-store", size=(FULL, 2.4), kind="drawing",
        alt="Two pairs of bars for the ways of a store before and after it pays one packet. For the cold store the "
            "second bar is half as high. For the hot store it is 99 percent as high, and the difference is hardly "
            "to be seen.")
def f(c):
    page(c, FULL, 2.4)
    for x, kept, s, t in ((0.8, 0.5, "cold store", "keeps 1/2"), (7.6, 0.99, "hot store", "keeps 99/100")):
        box(c, x, 0.9, x + 5.1, 5.3, fill=STORE)
        words(c, x + 2.55, 4.95, s, color=STORE)
        many_bar(c, x + 0.6, 1.2, x + 1.5, 4.4, won=False)
        many_bar(c, x + 3.6, 1.2, x + 4.5, 1.2 + 3.2 * kept)
        packet(c, x + 2.38, 2.6, a=0.32)
        arrow(c, (x + 1.85, 2.3), (x + 3.25, 2.3))
        words(c, x + 2.55, 3.25, "pays")
        words(c, x + 2.55, 0.45, t, color=MANY)
