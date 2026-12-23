"""F1, Chapter 9, fig:eig-prob-ring. A chain and a ring of three equal orbitals."""

import math

from _f1_09 import FIRST, KEEP

from chb.figlib import WIDE, figure


@figure("f1-09-prob-ring", size=(WIDE, 1.6), panels=2, kind="drawing",
        alt="Left, three balls in a row, joined by two lines. Right, three balls at the corners of a triangle, joined by three lines.")
def prob_ring(*cs):
    row = [(-1.4, 0), (0, 0), (1.4, 0)]
    ring = [(0.85 * math.cos(math.radians(a)), 0.85 * math.sin(math.radians(a)) - 0.1) for a in (210, 90, -30)]
    for c, at, lines, words in ((cs[0], row, ((0, 1), (1, 2)), "a chain"), (cs[1], ring, ((0, 1), (1, 2), (2, 0)), "a ring")):
        c.fixed = 1.0
        for i, j in lines:
            c.path([at[i], at[j]], color=KEEP, width=2.0)
        for k, p in enumerate(at):
            c.circle(p, 0.3, color=FIRST, fill="white", width=1.6)
            c.text(p, str(k + 1), pos="center", gap=0)
        c.view(-1.9, 1.9, -1.0, 1.2)
        c.caption = words
