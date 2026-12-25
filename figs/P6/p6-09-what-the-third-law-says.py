"""P6, Chapter 9, fig:lef-third-law. A crystal that finds its one way, and one that stops while it still has many."""

from _p6_09 import (
    FULL,
    GREY,
    MANY,
    SMALL,
    STORE,
    WAY,
    arrow,
    card,
    hatch,
    page,
    rect,
    words,
)
from chb.figlib import figure


@figure("p6-09-what-the-third-law-says", size=(FULL, 2.6), kind="drawing",
        alt="Two rows with three fields of twelve small squares, warm, cold and near 0 kelvin. Upper row: twelve blue squares, then four, "
            "then one. The entropy ends at zero. Lower row: twelve blue squares, then one blue square and eleven hatched ones, and the "
            "same again near 0 kelvin. The entropy ends at k times the logarithm of 12.")
def f(c):
    page(c, FULL, 2.6)
    for x, s in ((3.3, "warm"), (6.35, "cold"), (9.4, "near 0 K")):
        words(c, x, 6.2, s, color=STORE)
    c.segment((0.2, 5.9), (13.2, 5.9), color=STORE, width=0.8)
    d = 0.52
    for y, name, stages in ((4.4, ("it follows",), (12, 4, 1)), (1.75, ("it stops",), (12, -1, -1))):
        words(c, 0.25, y, name[0], pos="right")
        for x, n in zip((3.3, 6.35, 9.4), stages):
            for i in range(12):
                u, v = x + d * (i % 4 - 2), y + d * (0.5 - i // 4)
                on = i < n if n > 0 else i == 6
                rect(c, u + 0.04, v + 0.04, u + d - 0.04, v + d - 0.04, color=WAY if on else MANY if n < 0 else GREY,
                     fill=WAY if on else "white", k=0.45 if on else 0.0, width=0.9 if on or n < 0 else 0.4)
                if n < 0 and not on:
                    hatch(c, u + 0.04, v + 0.04, u + d - 0.04, v + d - 0.04)
        for u in (4.55, 7.6):
            arrow(c, (u, y), (u + 0.55, y), color=STORE, width=1.3)
    card(c, 11.0, 3.8, 13.2, 5.0, ["one way", r"$S_0 = 0$"], color=WAY)
    card(c, 11.0, 1.15, 13.2, 2.35, ["12 ways", r"$S_0 = k\ln 12$"], color=MANY)
    c.segment((0.2, 3.1), (13.2, 3.1), color=GREY, width=0.4)
    words(c, 6.35, 0.3, "Blue: a way that can still be reached. Hatched: a way in which it could be stuck as well.", size=SMALL, color=GREY)
