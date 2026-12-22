"""P1, Chapter 6, fig:orb-problem-wave-on-a-ring. De Broglie's idea for the circles of Bohr: three waves fit into the way round, and
three and a half do not. For a problem."""

import math

from _p1_06 import NEG, SHADE, page

from chb.figlib import WIDE, figure

R, HIGH = 1.45, 0.3


@figure("p1-06-problem-wave-on-a-ring", size=(WIDE, 1.75), kind="graph", aspect="auto",
        alt="Two dashed circles with a wave drawn along each. On the left the wave closes on itself after three wavelengths. On "
            "the right, after three and a half, the end meets the start at another height, and the line has a gap.")
def ring(c):
    page(c, 10.8, 4.45)
    for x, waves, words in ((2.7, 3.0, "three waves fit"), (8.1, 3.5, "three and a half do not")):
        c.circle((x, 2.6), R, color=SHADE, width=0.6, dash="dashed")
        pts = []
        for k in range(361):
            t = math.radians(k)
            r = R + HIGH * math.cos(waves * t)
            pts.append((x + r * math.cos(t), 2.6 + r * math.sin(t)))
        c.path(pts, color=NEG, width=1.4)
        gap = math.dist(pts[0], pts[-1])
        assert (gap < 1e-9) == (waves == 3.0)
        c.circle((x, 2.6), 0.07, color=None, fill="#C2410C", layer=3)
        c.text((x, 0.3), words, pos="center", gap=0)
