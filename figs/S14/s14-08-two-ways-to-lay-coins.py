"""S14, Chapter 8, fig:met-two-ways-to-lay-coins. Square rows and packed rows of equal coins, and who touches the marked one."""

import math

from _s14_08 import COIN, COPPER, STRUT, coin, packed, page, square

from chb.figlib import FULL, figure

W = 1.25


@figure("s14-08-two-ways-to-lay-coins", size=(FULL, 2.45), kind="drawing",
        alt="Equal coins in two patterns with four rows of four. In square rows the marked coin touches four others, which have the numbers 1 to 4. In packed rows it touches six, "
            "with the numbers 1 to 6.")
def two_ways_to_lay_coins(c):
    page(c, FULL, 2.45)
    for at, mid, words in ((square(1.3, 1.6, 4, 4, W), 5, "square rows: 4 neighbours"), (packed(7.5, 1.6, 4, 4, W), 5, "packed rows: 6 neighbours")):
        m, n = at[mid], 0
        for k, p in enumerate(at):
            touch = abs(math.dist(p, m) - W) < 1e-6
            n += touch
            coin(c, p, W / 2, COPPER if k == mid else COIN, pale=not touch and k != mid, words=str(n) if touch else None)
        c.text(((at[0][0] + max(p[0] for p in at)) / 2, 0.42), STRUT + words)
