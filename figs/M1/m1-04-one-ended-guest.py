"""M1, Chapter 4, fig:stg-one-ended-guest. Sixty units and three guests with one end make three chains."""

from _m1_04 import ONE, end, page, squares, words

from chb.figlib import FULL, figure

CHAINS = (23, 11, 26)


@figure("m1-04-one-ended-guest", size=(FULL, 1.7), kind="particles",
        alt="Three rows of squares with 23, 11 and 26 units. At the left end of each row stands a crossed square, the guest. At the right end of each row is a free full end.")
def guest(c):
    page(c, FULL, 1.7)
    assert sum(CHAINS) == 60
    for k, n in enumerate(CHAINS):
        y = 3.55 - 0.85 * k
        c.segment((0.5, y), (1.1, y), color=ONE, width=1.0)
        end(c, 0.5, y, "guest", 0.15)
        x = squares(c, 1.0, y, n, step=0.4)
        c.segment((x - 0.1, y), (x + 0.2, y), color=ONE, width=1.0)
        end(c, x + 0.3, y, "acid", 0.11)
    words(c, 0.35, 0.7, "the guest", pos="right")
    words(c, 12.9, 0.7, "a free end", pos="left")
