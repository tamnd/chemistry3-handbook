"""B3, Chapter 6, fig:trx-bead. Two starts with the same two boxes: one is wound on a bead, the other lies in a free piece between two beads."""

from itertools import pairwise

from _b3 import cross, hook, page
from _b3_01 import words
from _b3_06 import MACHINE, SIGMA, bead, double, polymerase
from chb.figlib import FULL, figure


@figure("b3-06-bead-in-the-way", size=(FULL, 2.1), aspect="auto", kind="drawing",
        alt="Two pieces of DNA with round beads. Left, three beads close together, and two coloured boxes lie on the thread of the middle one. The machine floats above and does not fit. Right, two beads with a long free piece between them, the two boxes lie on the free piece, and the machine sits on them.")
def bead_in_the_way(c):
    page(c, FULL, 2.1)
    y = 2.0
    for xs in ((1.1, 3.3, 5.5), (7.9, 12.4)):
        ways = [bead(c, x, y) for x in xs]
        for a, b in pairwise(ways):
            p, q = a[-1], b[0]
            if len(xs) == 2:
                polymerase(c, 10.35, 1.05, 1.9, 1.2)
                double(c, [p, (9.3, 0.98), (10.0, 0.95), (10.7, 0.95), (11.4, 0.98), q], width=3.4)
            else:
                double(c, [p, ((p[0] + q[0]) / 2, 0.95), q], width=3.4)
        if len(xs) == 3:
            way = ways[1]
            for i, ink in ((44, SIGMA), (58, MACHINE)):
                c.path(way[i - 4:i + 5], color=ink, width=5.6)
    polymerase(c, 3.3, 4.2, 1.8, 1.0)
    cross(c, 4.75, 4.2, 0.2)
    for x, ink in ((9.95, SIGMA), (10.75, MACHINE)):
        c.segment((x - 0.2, 0.95), (x + 0.2, 0.95), color=ink, width=5.6)
    hook(c, 10.35, 2.2, 0.22)
    words(c, 3.3, 0.35, "the start lies on a bead")
    words(c, 10.35, 0.15, "the start lies free")
