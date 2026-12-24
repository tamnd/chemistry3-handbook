"""F7, Chapter 4, fig:mtb-fill. The table of the six moves of ammonia, filled in four steps."""

from _f7 import page
from _f7_04 import SIX, grid, product, soft

from chb.figlib import FULL, figure


def step(i, j):
    """The step in which a box is filled: with E, turns, a turn and a mirror, two mirrors."""
    if i == 0 or j == 0:
        return 0
    return 1 if i < 3 and j < 3 else 3 if i > 2 and j > 2 else 2


@figure("f7-04-fill-the-table-of-ammonia", size=(FULL, 3.5), kind="drawing",
        alt="Four times the table of the six moves of ammonia. In the first one only the row and the column of E are full. In the second one the four products of two turns are added, in the third one the twelve products of a turn and a mirror, which are mirrors, and in the fourth one the nine products of two mirrors, which are turns or E. The new boxes of each step are shaded.")
def fill(c):
    page(c, FULL, 3.5)
    words = ("1. with E", "2. two turns", "3. a turn and a mirror", "4. two mirrors")
    for k in range(4):
        x, y = 1.5 + 6.6 * (k % 2), 8.3 - 4.35 * (k // 2)
        c.text((x + 2.08, y + 0.25), words[k], size="small", tick=True)
        grid(c, x, y, SIX, product(SIX), 0.54, shade=lambda i, j, n, k=k: soft(n) if step(i, j) == k else None,
             hidden=[(i, j) for i in range(6) for j in range(6) if step(i, j) > k], size="small")
