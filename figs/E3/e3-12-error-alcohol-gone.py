"""E3, Chapter 12, fig:mbc-error-gone. A wrong and a right picture of a hot liquid with alcohol."""

from _e3_12 import (
    ALCOHOL,
    BACK,
    FULL,
    INK,
    WATER,
    ball,
    cross,
    drop,
    figure,
    hook,
    page,
    tint,
    words,
)


@figure("e3-12-error-alcohol-gone", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Two pots with a liquid. In the left one, crossed out, only teal balls of alcohol rise and none is left in the liquid. "
            "In the right one alcohol and blue drops of water rise together, and some alcohol is still in the liquid.")
def error_alcohol_gone(c):
    page(c, FULL, 2.6)
    for x, name in ((3.4, "the mistake"), (10.05, "what happens")):
        words(c, x, 6.2, name)
        c.polygon([(x - 2.0, 1.1), (x + 2.0, 1.1), (x + 2.0, 2.9), (x - 2.0, 2.9)], fill=tint(WATER, 0.85), color=None, layer=BACK)
        c.path([(x - 2.0, 3.4), (x - 2.0, 1.1), (x + 2.0, 1.1), (x + 2.0, 3.4)], color=INK, width=1.8)
        c.segment((x - 2.0, 2.9), (x + 2.0, 2.9), color=WATER, width=1.0)
        for k in range(10):
            drop(c, x - 1.65 + 0.82 * (k % 5), 1.35 + 0.8 * (k // 5), 0.12)
    for x, y in ((1.8, 3.9), (2.5, 4.7), (3.2, 4.0), (3.9, 4.75), (4.6, 4.05), (5.1, 4.9)):
        ball(c, x, y, ALCOHOL, 0.15)
    cross(c, 3.4, 5.35, 0.25)
    words(c, 3.4, 0.5, "all the alcohol goes first", color="#B91C1C")
    for x, y in ((8.5, 4.0), (9.6, 4.85), (10.7, 4.0), (11.6, 4.8)):
        ball(c, x, y, ALCOHOL, 0.15)
    for x, y in ((9.0, 4.65), (10.1, 3.95), (11.2, 4.5), (8.2, 4.9), (11.8, 3.9), (10.4, 5.1)):
        drop(c, x, y - 0.05, 0.12)
    for x, y in ((8.8, 1.85), (10.45, 1.9), (11.3, 1.6)):
        ball(c, x, y, ALCOHOL, 0.15)
    hook(c, 12.6, 5.35, 0.25)
    words(c, 10.05, 0.5, "both go, and some alcohol is left", color="#15803D")
