"""P5, Chapter 12, fig:ftr-lab-sum. The two waves of the lab and their sum."""

import math

from _p5_10 import FULL, GREY, INK, Graph, W, figure, page, say, says

H = 3.0
SIGNAL = (16, 4, -13, -9, 6, 9, 1, -4, -4, -4, 1, 9, 6, -9, -13, 4)
B, C = "#0F766E", "#C2410C"


@figure("p5-12-lab-the-sum", size=(FULL, H), kind="graph",
        alt="Above, two waves over 16 micrometres: one with three full waves and the height 10, one with four full waves and the height 6. Below, their sum, with sixteen dots at the whole micrometres.")
def draw(c):
    page(c, FULL, H)
    v = [k / 12 for k in range(193)]
    b, d = ([(x, h * math.cos(2 * math.pi * n * x / 16)) for x in v] for h, n in ((10, 3), (6, 4)))
    for k, s in enumerate(SIGNAL):
        assert abs(b[12 * k][1] + d[12 * k][1] - s) < 0.6
    g1 = Graph(c, (1.6, 5.0, W - 0.35, 7.2), (0, 16), (-11, 11))
    g2 = Graph(c, (1.6, 1.15, W - 0.35, 4.6), (0, 16), (-17, 17))
    g1.line(b, B, 1.6)
    g1.line(d, C, 1.6)
    say(c, 0.2, 6.6, "10 × B", pos="right", color=B)
    say(c, 0.2, 5.7, "6 × C", pos="right", color=C)
    for g in (g1, g2):
        c.segment((g.r[0], g.y(0)), (g.r[2], g.y(0)), color=GREY, width=0.5)
    g2.line([(p[0], p[1] + q[1]) for p, q in zip(b, d, strict=True)], INK, 1.5)
    for k, s in enumerate(SIGNAL):
        g2.dot(k, s, 0.1, INK)
    g2.frame((), (0, 4, 8, 12, 16), grid=False)
    say(c, 0.2, 2.9, "the sum", pos="right")
    g2.names("difference of the two ways, µm")
    says(c, 5.0, 0.37, "calculated")
