"""P1, Chapter 6, fig:orb-box-levels. The waves of an electron in a room of 1 nm, each one on its level."""

import math

from _p1_06 import SHADE
from _p1_06b import TEAL, box

from chb.figlib import WIDE, figure


@figure("p1-06-box-levels", size=(WIDE, 2.9), kind="graph", aspect="auto",
        alt="A room of one nanometre between two walls, with the energy upward. Four levels are drawn as lines at 0.38, 1.50, "
            "3.38 and 6.02 electronvolts, so the distance from step to step grows. On each level lies its wave: one, two, "
            "three and four half waves. The zero of the energy lies below the lowest level, and nothing is there.")
def box_levels(c):
    s, w = 0.78, 4.2
    for x, d in ((0, -1), (w, 1)):
        c.polygon([(x, 0), (x + 0.2 * d, 0), (x + 0.2 * d, 5.35), (x, 5.35)], color=None, fill="#C9CED6")
        c.segment((x, 0), (x, 5.35), color="ink", width=1.0)
    c.segment((0, 0), (w, 0), color="muted", width=0.7, dash="dashed")
    c.text((-0.25, 0), "0", pos="left", gap=3, size="footnotesize")
    for j in (1, 2, 3, 4):
        y = box(j, 1) * s
        c.segment((0, y), (w, y), color=SHADE, width=0.7)
        c.path([(w * i / 160, y + 0.3 * math.sin(math.pi * j * i / 160)) for i in range(161)], color=TEAL, width=1.5)
        c.text((-0.25, y), f"{box(j, 1):.2f}", pos="left", gap=3, size="footnotesize")
        c.text((w + 0.3, y), f"{j} half wave{'s' if j > 1 else ''}" + (f", {j * j} times the lowest" if j > 1 else ", the lowest level"),
               pos="right", gap=3, size="footnotesize")
    c.text((-0.25, 5.45), "eV", pos="left", gap=3)
    c.arrow((w / 2, -0.35), (0, -0.35), color="ink", width=0.7)
    c.arrow((w / 2, -0.35), (w, -0.35), color="ink", width=0.7)
    c.text((w / 2, -0.35), "1 nm", pos="below", gap=3)
