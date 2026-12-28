"""T6, Chapter 8, Section 6. The salt of test 2.1: what was found, and four places for the rest."""

import math

from _t6 import REAL, WRONG, page, panel, rect, says, tint, words
from _t6_08 import FULL, READINGS, figure, same, test

H = 3.3
FOUND = test("2.1", READINGS["2.1"][0][1])["found"]
same(FOUND, 0.63, 2)


def small(c, x, y, f, g):
    """The record (full) and what it would be without the fault (dashed)."""
    c.path([(x, y), (x + 2.45, y)], arrow="->", width=0.9)
    c.path([(x, y), (x, y + 2.45)], arrow="->", width=0.9)
    c.path([(x + 2.25 * i / 60, y + 2.0 * g(i / 20)) for i in range(61)], color=WRONG, width=1.2, dash="dashed")
    c.path([(x + 2.25 * i / 60, y + 2.0 * f(i / 20)) for i in range(61)], color=REAL, width=1.8)


@figure("t6-08-what-was-found", size=(FULL, H), kind="drawing",
        alt="A bar for all the salt of test 2.1: 63 percent was found, 37 percent was never seen. Below it four cards for the rest. One: below the zero, and then the tail is cut. Two: in a stream that is larger than the meter says, and then the shape is right and the account is wrong. Three: still on the floor, and then a long thin tail is missing. Four: past the probe on the bottom of the pipe, and then the early part is too low.")
def way(c):
    page(c, FULL, H)
    x0, x1, y = 0.3, 13.1, 6.9
    xm = x0 + (x1 - x0) * FOUND
    rect(c, x0, y, xm, y + 0.9, colour=REAL, width=1.4, fill=tint(REAL, 0.6))
    rect(c, xm, y, x1, y + 0.9, colour=WRONG, width=1.4, dash="dashed")
    words(c, (x0 + xm) / 2, y + 0.45, rf"found: {100 * FOUND:.0f} \%")
    words(c, (xm + x1) / 2, y + 0.45, rf"never seen: {100 - 100 * FOUND:.0f} \%", colour=WRONG)
    e = lambda u: 1.05 * (1 - math.exp(-9 * u)) * math.exp(-1.2 * u)  # noqa: E731
    cards = (("below the zero?", lambda u: max(0.0, e(u) - 0.13), e, ("The thin tail", "is cut off.")),
             ("a larger stream?", lambda u: 0.65 * e(u), e, ("The shape is right,", "the account wrong.")),
             ("on the floor?", lambda u: 0.93 * (1 - math.exp(-9 * u)) * math.exp(-1.7 * u), lambda u: e(u) * 0.85 + 0.09 * min(1, 2 * u), ("It would come late", "and thin.")),
             ("under the probe?", lambda u: e(u) * min(1.0, 0.45 + 0.75 * u), e, ("The early part", "is too low.")))
    for k, (name, f, g, note) in enumerate(cards):
        x = 0.1 + 3.34 * k
        panel(c, x, 0.95, x + 3.2, 6.25, name)
        small(c, x + 0.4, 2.85, f, g)
        words(c, x + 1.6, 1.8, note)
    c.path([(xm + 0.05, y - 0.12), ((xm + x1) / 2, y - 0.32), (x1 - 0.05, y - 0.12)], color=WRONG, width=1.0)
    says(c, 13.3, 0.35, "measured share, first reading as zero; small curves drawn, dashed: with all the salt")
