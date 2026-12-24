"""F7, Chapter 5, fig:mtx-how-many. Four matrices with filled and empty boxes."""

import numpy as np
from _f7 import page
from _f7_05 import ATOM, tiles

from chb.figlib import FULL, figure

C = np.zeros((3, 3))
C[0, 0] = 0.5
C[1:, 1:] = 0.5
D = np.zeros((4, 4))
for pair in ((0, 2), (1, 3)):
    for i in pair:
        for j in pair:
            D[i, j] = 0.5
FOUR = {"A": 0.5 * np.eye(3), "B": 0.5 * ATOM["C3"], "C": C, "D": D}


def blocks(m):
    """How many groups of rows stay together when rows and columns may change their order."""
    left, count = set(range(len(m))), 0
    while left:
        group = {left.pop()}
        while more := {j for i in group for j in left if m[i, j] or m[j, i]}:
            group |= more
            left -= more
        count += 1
    return count


@figure("f7-05-check-how-many-blocks", size=(FULL, 1.45), kind="drawing",
        alt="Four squares with filled and empty boxes. A, 3 by 3: only the diagonal is filled. B, 3 by 3: filled are row 1 column 3, row 2 column 1 and row 3 column 2. C, 3 by 3: filled are the upper left box and the four boxes of the last two rows and columns. D, 4 by 4: filled are rows 1 and 3 in columns 1 and 3, and rows 2 and 4 in columns 2 and 4.")
def how_many(c):
    page(c, FULL, 1.45)
    for k, (name, m) in enumerate(FOUR.items()):
        x = 1.75 + 3.33 * k
        tiles(c, (x, 1.45), m, 0.58)
        c.text((x, 3.05), name)
    assert [blocks(m) for m in FOUR.values()] == [3, 1, 2, 2]
