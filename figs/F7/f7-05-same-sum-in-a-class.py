"""F7, Chapter 5, fig:mtx-same-sum. The three mirrors of ammonia for the arrows x and y and for the atoms, with the diagonal marked."""

import numpy as np
from _f7 import MIRROR, page
from _f7_05 import ATOM, PLACE, TEX, TWO, ammonia, matrix, polar, tint

from chb.figlib import FULL, figure


@figure("f7-05-same-sum-in-a-class", size=(FULL, 3.0), kind="drawing",
        alt="Three columns for the mirrors sigma 1, sigma 2 and sigma 3, each with ammonia from above and its mirror line. Below are the squares for x and y, with the diagonals 1 and minus 1, then minus one half and one half twice: the sum is always 0. At the bottom are the squares for the three atoms, with a single 1 on the diagonal, in another box each time: the sum is always 1.")
def class_sum(c):
    page(c, FULL, 3.0)

    def on(i, j):
        return tint(MIRROR, 0.82) if i == j else None

    for k, name in enumerate(("s1", "s2", "s3")):
        x = 2.0 + 4.0 * k
        at = (x, 6.4)
        c.segment(polar(1.05, PLACE[k] + 180, at), polar(1.05, PLACE[k], at), color=MIRROR, width=1.3, dash="dashed")
        ammonia(c, at, 0.68, 0, 0.17)
        c.label((x + 1.45, 6.4), TEX[name], pos="center", color=MIRROR)
        matrix(c, (x, 4.05), TWO[name], cell=(0.92, 0.76), shade=on)
        matrix(c, (x, 1.45), ATOM[name], cell=(0.68, 0.62), shade=on)
        assert abs(np.trace(TWO[name])) < 1e-6 and np.trace(ATOM[name]) == 1
    for y, words in ((4.05, "sum 0"), (1.45, "sum 1")):
        c.text((12.5, y), words)
