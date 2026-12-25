"""P6, Chapter 10, fig:vir-check-double. Two kinds of balls with the rooms that they close."""

from _p6_10 import BACK, GREY, NARROW, ball, page, tint, words

from chb.figlib import figure


@figure("p6-10-check-double-diameter", size=(NARROW, 2.3), kind="drawing",
        alt="On the left a small ball in the middle of a pale ball with twice its radius. On the right the same picture with "
            "all lengths twice as large.")
def fig(c):
    page(c, NARROW, 2.3)
    for x, r in ((2.4, 0.6), (8.2, 1.2)):
        c.circle((x, 3.15), 2 * r, color=GREY, width=1.1, fill=tint(GREY, 0.84), layer=BACK)
        ball(c, x, 3.15, r)
    words(c, 2.4, 0.35, "diameter 1")
    words(c, 8.2, 0.35, "diameter 2")
