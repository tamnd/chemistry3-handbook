"""P6, Chapter 3, fig:prt-check-three. One state below and two above, with empty places for the entropy."""

from _p6_03 import FULL, GREY, STORE, box, page, words

from chb.figlib import figure


@figure("p6-03-check-entropy-of-three", size=(FULL, 2.2), kind="drawing",
        alt="In the middle a ladder with one state below and two states side by side above. On the left a cold "
            "store and an empty line for the entropy. On the right a hot store and an empty line for the entropy.")
def f(c):
    page(c, FULL, 2.2)
    c.segment((6.2, 1.9), (7.3, 1.9), width=1.3)
    for x in (5.55, 6.9):
        c.segment((x, 4.2), (x + 1.05, 4.2), width=1.3)
    words(c, 6.75, 4.75, "two states")
    words(c, 6.75, 1.4, "one state")
    c.arrow((6.75, 2.05), (6.75, 4.05), color="#BE123C", width=1.0)
    for x, s in ((0.7, "a cold store"), (9.4, "a hot store")):
        box(c, x, 2.5, x + 3.3, 4.6, fill=STORE)
        words(c, x + 1.65, 3.55, s, color=STORE)
        words(c, x, 1.4, "$S$ =", pos="right")
        c.segment((x + 0.8, 1.2), (x + 3.0, 1.2), width=0.8, color=GREY)
