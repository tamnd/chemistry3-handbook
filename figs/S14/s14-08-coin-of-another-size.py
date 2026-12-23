"""S14, Chapter 8, fig:met-coin-of-another-size. A row that slides over equal atoms, and a row that a larger atom stops."""

import math

from _s14_08 import COPPER, EDGE, MARK, PUSH, STRUT, TIN, ball, page

from chb.figlib import FULL, figure

R, BIG, FLOOR = 0.43, 1.2 * 0.43, 2.0


def rest(a, ra, b, rb, r=R):
    """The middle of a ball of radius r that lies on two balls, from above."""
    long, ta, tb = math.dist(a, b), ra + r, rb + r
    t = (long ** 2 + ta ** 2 - tb ** 2) / (2 * long)
    h = math.sqrt(ta ** 2 - t ** 2)
    ux, uy = (b[0] - a[0]) / long, (b[1] - a[1]) / long
    return a[0] + t * ux - h * uy, a[1] + t * uy + h * ux


@figure("s14-08-coin-of-another-size", size=(FULL, 1.9), kind="crystal",
        alt="Two pairs of rows from the side. On the left seven equal balls lie in the lower row, and four balls of the upper row slide over them to the right. On the right one ball of "
            "the lower row is larger and sticks out, and the first ball of the upper row stands against it.")
def coin_of_another_size(c):
    page(c, FULL, 1.9)
    for x0, big in ((0.15, None), (7.0, 5)):
        x, row = x0, []
        for j in range(7):
            r = BIG if j == big else R
            row.append(((x + r, FLOOR + r) if not row else (row[-1][0][0] + math.sqrt((row[-1][1] + r) ** 2 - (row[-1][1] - r) ** 2), FLOOR + r), r))
        for p, r in row:
            ball(c, p, r, TIN if r == BIG else COPPER)
        hollow = [rest(*a, *b) for a, b in zip(row, row[1:])]
        for p in hollow[:4]:
            c.circle(p, R, color=EDGE[COPPER], width=0.8, dash="dashed")
        after = hollow[2:6] if big is None else hollow[1:5]
        for p in after:
            ball(c, p, R, COPPER)
        y = after[-1][1] + 0.78
        c.arrow((x0 + 0.5, y), (x0 + (4.6 if big is None else 3.0), y), color=PUSH, width=2.2)
        c.text((x0 + 0.5, y + 0.38), STRUT + "push", pos="right", gap=0, color=PUSH)
        if big is not None:
            top = FLOOR + 2 * R
            c.arrow((row[5][0][0] + 1.0, top + 0.95), (row[5][0][0] + 0.3, top + 0.28), color=MARK, width=1.2)
            c.text((row[5][0][0] + 1.05, top + 1.2), STRUT + "bump", color=MARK)
        c.text((x0 + 3.0, 0.95), STRUT + ("equal atoms:" if big is None else "one larger atom:"))
        c.text((x0 + 3.0, 0.42), STRUT + ("the row slides" if big is None else "the row stops"))
