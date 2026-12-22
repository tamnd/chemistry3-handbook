"""F1, Chapter 8, fig:vec-components. One bond of water with its shadows on the two axes."""

import math

from _f1_08 import FIRST, HEAVY, OH2, SECOND, SUM

from chb.figlib import WIDE, figure

K = 5.2


@figure("f1-08-components", size=(WIDE, 2.3), kind="graph",
        alt="An arrow of 0.958 angstrom starts at the zero of two axes and points to the lower right, 37.76 degrees below the x axis. "
            "Dashed lines lead from its tip to the axes. The shadow on the x axis is r cosine alpha, 0.757 angstrom. The shadow on "
            "the y axis is r sine alpha, minus 0.587 angstrom.")
def components(c):
    c.fixed = 1.0
    x, y = K * OH2[0], K * OH2[1]
    angle = math.degrees(math.atan2(-OH2[1], OH2[0]))
    assert round(angle, 2) == 37.76 and round(0.9578 * math.cos(math.radians(angle)), 3) == 0.757
    c.arrow((-1.0, 0), (6.0, 0), color="muted", width=0.9)
    c.arrow((0, -3.8), (0, 1.0), color="muted", width=0.9)
    c.label((6.1, 0), "x", pos="right", gap=0)
    c.label((0, 1.1), "y", pos="above", gap=0)
    c.segment((x, 0), (x, y), color="muted", width=0.8, dash="dashed")
    c.segment((0, y), (x, y), color="muted", width=0.8, dash="dashed")
    c.segment((0, 0), (x, 0), color=SECOND, width=3.0)
    c.segment((0, 0), (0, y), color=SUM, width=3.0)
    c.arrow((0, 0), (x, y), color=FIRST, width=HEAVY)
    c.angle((0, 0), (x, y), (1, 0), r"\alpha", r=30)
    c.label((x / 2, 0.1), r"r\cos\alpha = 0.757", pos="above", gap=2, color=SECOND)
    c.label((-0.1, y / 2), r"r\sin\alpha = -0.587", pos="left", gap=3, color=SUM)
    c.label((0.62 * x, 0.62 * y), "r = 0.958", pos="below left", gap=4, color=FIRST)
