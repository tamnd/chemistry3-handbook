"""F1, Chapter 9, fig:eig-allyl-butadiene. The levels of chains of two, three and four, with the arrow of each level as bars."""

from _f1_09 import KEEP, num
from _f1_09c import bars, chain, electrons, solve

from chb.figlib import FULL, figure


@figure("f1-09-allyl-butadiene", size=(FULL, 3.3), panels=3, kind="drawing",
        alt="Three diagrams of levels. Two orbitals: minus 1 above and 1 below, with two electrons below. Three: minus 1.414, 0 and 1.414, "
            "with two electrons in the lowest level and one at 0. Four: minus 1.618, minus 0.618, 0.618 and 1.618, with two electrons in "
            "each of the two lower levels. Bars beside each level show the signs: all up in the lowest one, and up and down in turn in "
            "the highest one.")
def allyl_butadiene(*cs):
    for c, n, words in zip(cs, (2, 3, 4), ("two: ethene", "three: the allyl radical", "four: buta-1,3-diene"), strict=True):
        w, v = solve(chain(n))
        c.path([(0, 0), (4.4, 0)], color="light", width=0.8, dash="dashed")
        for j in range(n):
            y = -1.45 * w[j]                           # a large x is a low level
            c.path([(1.0, y), (1.95, y)], color=KEEP, width=2.2)
            c.text((0.85, y), "0" if abs(w[j]) < 1e-9 else num(w[j], 0 if n == 2 else 3), pos="left", gap=0)
            electrons(c, 1.475, y, max(0, min(2, n - 2 * j)))
            bars(c, 3.15, y, v[:, j], high=0.62)
        c.view(-0.5, 4.4, -2.9, 2.9)
        c.caption = words
