"""P2, Chapter 1, fig:eqp-kernel-line. The coefficients of the ethanol flame as points in space: the balanced equations
lie on one line. The moving figure is interactive/kernel-line."""

import math

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib.models import view

ALT = ("Three axes: ethanol 0 to 3, oxygen 0 to 9 and carbon dioxide 0 to 6. A straight line runs from the corner "
       "through the points (1, 3, 2), (2, 6, 4) and (3, 9, 6), and each has a dashed line down to the floor. The point (2, 3, 1) "
       "lies far below the line and is marked with a cross.")
TURN, TILT = -32, 20
SIZE = (1.35, 0.62, 0.62)                      # cm for one molecule of ethanol, of oxygen and of carbon dioxide
SOLUTION = (1, 3, 2)


def wrong(a, b, c):
    """The atoms that do not fit when water takes all the hydrogen: carbon and oxygen, in minus out."""
    water = 3 * a
    return 2 * a - c, a + 2 * b - 2 * c - water


assert wrong(1, 3, 2) == wrong(2, 6, 4) == (0, 0) and wrong(2, 3, 1) == (3, 0)
ch.conserved({"C2H5OH": 1, "O2": 3}, {"CO2": 2, "H2O": 3})


@figure("p2-01-kernel-line", size=(FULL, 2.9), alt=ALT, kind="graph")
def kernel_line(c):
    def P(a, b, d):
        q = view([a * SIZE[0], d * SIZE[2], -b * SIZE[1]], TURN, TILT)
        return q[0], q[1]

    for a in range(4):
        c.segment(P(a, 0, 0), P(a, 9, 0), color="light", width=0.5)
    for b in range(0, 10, 3):
        c.segment(P(0, b, 0), P(3, b, 0), color="light", width=0.5)
    c.arrow(P(0, 0, 0), P(3.5, 0, 0), color="muted", width=0.9)
    c.arrow(P(0, 0, 0), P(0, 10.2, 0), color="muted", width=0.9)
    c.arrow(P(0, 0, 0), P(0, 0, 6.9), color="muted", width=0.9)
    for a in (1, 2, 3):
        c.label(P(a, 0, 0), str(a), pos="below", size="small", color="muted")
    for b in (3, 6, 9):
        c.label(P(3, b, 0), str(b), pos="below right", size="small", color="muted")
    for d in (2, 4, 6):
        c.tick(P(0, 0, d), direction=(1, 0))
        c.label(P(0, 0, d), str(d), pos="left", size="small", color="muted")
    c.label(P(3.5, 0, 0), ch.tex("C2H5OH"), pos="right")
    c.label(P(0, 10.2, 0), ch.tex("O2"), pos="right")
    c.label(P(0, 0, 6.9), ch.tex("CO2"), pos="above")
    c.segment(P(0, 0, 0), P(*(3 * s for s in SOLUTION)), color="accent", width=1.8)
    for n in (1, 2, 3):
        p = [n * s for s in SOLUTION]
        c.segment(P(*p), P(p[0], p[1], 0), color="muted", width=0.7, dash="dashed")
        c.segment(P(p[0], p[1], 0), P(p[0], 0, 0), color="muted", width=0.7, dash="dashed")
        c.point(P(*p), color="accent", r=2.8)
        c.label(P(*p), "({}, {}, {})".format(*p), pos="above left", color="accent", gap=3)
    q = P(2, 3, 1)
    c.segment(q, P(2, 3, 0), color="muted", width=0.7, dash="dashed")
    for s in (-1, 1):
        c.segment((q[0] - 0.11, q[1] - 0.11 * s), (q[0] + 0.11, q[1] + 0.11 * s), color="ink", width=1.6)
    c.label(q, "(2, 3, 1)", pos="left", gap=5)
    assert math.dist(q, P(2, 6, 4)) > 0.5
