"""P1, Chapter 12, fig:mag-problem-three-atoms. Three waves in a row, and three hydrogen atoms in a line and in a triangle."""

import math

from _p1_12 import DOWN, MARK, UP, body

from chb.figlib import FULL, figure


def act(c, p, q):
    """A pair of waves that act on each other."""
    c.segment(p, q, color=MARK, width=1.0, dash="dashed")


@figure("p1-12-problem-three-atoms", size=(FULL, 2.3), kind="drawing",
        alt="Three drawings. (a) Three upright p waves in a row with the amounts c1, c2 and c3; a dashed line marked beta joins "
            "neighbours only. (b) Three hydrogen atoms in a line, with two dashed lines between neighbours. (c) Three hydrogen "
            "atoms in a triangle, with three dashed lines.")
def three_atoms(c):
    c.fixed = 1.0
    for i in range(3):
        x = 1.5 * i
        if i < 2:
            act(c, (x + 0.1, 0), (x + 1.4, 0))
            c.label((x + 0.75, 0), r"\beta", pos="above", gap=2, color=MARK)
        body(c, (x, 0), 0.0, (0, 1, 0), 0.38, colors=(DOWN, UP))
        c.circle((x, 0), 0.06, fill="ink", color=None)
        c.label((x, -1.35), rf"c_{i + 1}", pos="below", gap=2)
    c.text((1.5, 1.6), "(a) three p waves", pos="above", gap=2)
    x, d = 5.4, 1.15
    line = [(x + d * i, 0) for i in range(3)]
    side = 1.45
    m = 10.7
    tri = [(m + side / math.sqrt(3) * math.cos(math.radians(a)), side / math.sqrt(3) * math.sin(math.radians(a)) - 0.12)
           for a in (90, 210, 330)]
    for p, q in ((line[0], line[1]), (line[1], line[2]), (tri[0], tri[1]), (tri[1], tri[2]), (tri[2], tri[0])):
        act(c, p, q)
    for p in line + tri:
        c.circle(p, 0.27, fill="white", color="ink", width=1.0)
        c.label(p, r"\mathrm{H}", pos="center")
    c.text((x + d, 1.6), "(b) a line", pos="above", gap=2)
    c.text((m, 1.6), "(c) a triangle", pos="above", gap=2)
