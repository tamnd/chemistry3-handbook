"""P5, Chapter 9, fig:cfl-alternate. Equal bonds in a dye of Q1, and bonds that take turns in the carrot chain."""

import math

from _p5_09 import FULL, GREY, JUMP, W, figure, np, page, say
from _rows_09 import MINUS, PLUS, row

H = 3.2


@figure("p5-09-bonds-that-alternate", size=(FULL, H), kind="structure",
        alt="Above, a chain with a nitrogen atom at each end is drawn twice, with the double bonds moved by one place, and beside it a chain in which all bonds are alike. Below, a chain of 22 carbon atoms with short thick and long thin bonds by turns. Under it the last filled wave has eleven humps, and in the middle each hump lies on a short bond. The first empty wave has twelve humps, and in the middle they lie on long bonds.")
def draw(c):
    page(c, FULL, H)
    say(c, 0.4, 7.7, "a dye of Q1")
    for k, (x, bonds) in enumerate(((0.75, (2, 1, 2, 1, 2, 1)), (4.95, (1, 2, 1, 2, 1, 2)), (9.55, (1.5,) * 6))):
        at = row(c, x, 6.85, bonds, 0.46, 0.5)
        for a, name in ((at[0] - 0.22, "N"), (at[-1] + 0.22, "N")):
            say(c, a, 6.85, name, pos="center")
        plus = {0: at[0] - 0.22, 1: at[-1] + 0.22}.get(k)
        if plus:
            say(c, plus, 7.22, "$+$", pos="center", size="footnotesize")
    c.arrow((4.02, 6.85), (4.55, 6.85), color=GREY, width=1.0, both=True)
    say(c, 8.8, 6.85, "so", pos="center", color="mutedtext")
    say(c, 0.75, 6.25, "two equally good drawings", color="mutedtext")
    say(c, 9.4, 6.25, "all bonds alike", color="mutedtext")
    c.segment((0.4, 5.85), (W - 0.4, 5.85), color="mutedtext", width=0.4)
    say(c, 0.4, 5.45, "the carrot chain")
    short, long = 0.46, 0.55
    x0 = 1.35
    at = row(c, x0, 4.75, (2, 1) * 10 + (2,), short, long)
    say(c, at[-1], 5.3, "22 carbon atoms, 11 short bonds", pos="left", color="mutedtext")
    # a wave of the box with walls one bond outside, written on the real places of the atoms
    place = np.array([at[0] - long, *at, at[-1] + long])
    s = np.linspace(0, 23, 700)
    x = np.interp(s, np.arange(24), place)
    for n, y, name, note in ((11, 3.2, "last filled wave", "humps on the short bonds"), (12, 1.35, "first empty wave", "humps on the long bonds")):
        v = 0.5 * np.sin(math.pi * n * s / 23)
        for j in range(n):
            k = (s >= 23 * j / n) & (s <= 23 * (j + 1) / n)
            c.path([(float(x[k][0]), y), *[(float(a), y + float(b)) for a, b in zip(x[k], v[k], strict=True)], (float(x[k][-1]), y)], closed=True, color=JUMP, width=0.9, fill=PLUS if j % 2 == 0 else MINUS)
        c.segment((place[0], y), (place[-1], y), color="ink", width=0.5)
        say(c, 0.4, y + 0.82, name)
        say(c, W - 0.4, y - 0.85, "in the middle: " + note, pos="left", color="mutedtext")
    for j in range(10, 13):
        m = (at[j - 1] + at[j]) / 2
        c.segment((m, 4.6), (m, 0.95), color="mutedtext", width=0.5, dash="dotted")
