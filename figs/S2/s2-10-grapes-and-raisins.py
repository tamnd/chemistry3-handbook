"""S2, Chapter 10, fig:wtr-grapes-and-raisins. The opening: a bowl of grapes and a bowl of raisins."""

from _s2 import TABLE, Art, ground, page, shadow
from _s2_10 import GRAPE, RAISIN, dish, fruit, hollow

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-10-grapes-and-raisins", size=(FULL, 2.5), kind="drawing",
        alt="Two equal blue bowls on a table. The left bowl is full of round, smooth, green grapes. The right bowl has small, brown, wrinkled raisins.")
def grapes_and_raisins(c):
    page(c, FULL, 2.5)
    ground(c, 0.05, 0.05, 13.4, 2.54 * 2.5 - 0.05, floor=3.0, under=TABLE)
    for x, colours, r, dry, rows in ((3.6, GRAPE, 0.31, 0.0, ((1.02, 4), (1.4, 3), (1.75, 2))), (9.85, RAISIN, 0.17, 1.0, ((0.98, 7), (1.15, 6), (1.3, 4)))):
        a = Art(c, (x, 1.0), 1.95)
        shadow(a, 1.3, 0.02)
        hollow(a)
        for j, (y, n) in enumerate(rows):
            for k in range(n):
                fruit(a, ((k - (n - 1) / 2) * 1.85 * r, y + 0.04 * ((k + j) % 2)), r, colours, dry, turn=37 * k + 20 * j if dry else 0)
        dish(a)
