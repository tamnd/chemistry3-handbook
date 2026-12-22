"""P1, Chapter 1, fig:ato-needle. The tip of a needle over the atoms of a surface, and the way of the tip.

The atoms are drawn 0.25 nm wide, and 1 nm is 4 cm. An atom of the second row stands about 0.2 nm further back, so with a
factor of ten for each 0.1 nm it carries 1/100 of the current of the last atom. The width of the arrows only shows large and small.
"""

import math

from _p1_01 import GRAIN, MARK

from chb.figlib import FULL, figure, tint

COLOURS = "real"   # dark mode of the site keeps them
W, GAP, HIGH = 1.0, 1.9, 0.87                                      # the width of an atom and the gap between the centres' rims, in cm
NEEDLE, GROUND = tint(MARK, 0.6), tint("ink", 0.72)
assert f"{0.25 * math.sqrt(3) / 2:.1f}" == "0.2"


@figure("p1-01-needle-over-atoms", size=(FULL, 3.5), kind="apparatus",
        alt="Two rows of grey balls are the surface. Over them hangs a needle of blue-green balls with one single ball at its "
            "lower end. A thick arrow goes from this ball to the surface, and thin dashed arrows from the two balls behind it. "
            "A dashed wavy line shows that the tip rises over each atom and sinks between two.")
def needle(c):
    r = W / 2
    for i in range(12):
        c.circle((i * W, 0), r, fill=GROUND, width=0.6)
    for i in range(11):
        c.circle(((i + 0.5) * W, -HIGH * W), r, fill=GROUND, width=0.6)
    t = 4.0
    y0 = 2 * r + GAP
    way = [(x / 20, y0 + 0.13 * math.cos(2 * math.pi * x / 20 / W)) for x in range(10, 211)]
    c.path(way, color=MARK, dash="dashed", width=1.0)
    y0 += 0.13
    for row in (4, 3, 2, 1, 0):
        for k in range(row + 1):
            c.circle((t + (k - row / 2) * W, y0 + row * HIGH * W), r, fill=NEEDLE if row else tint(GRAIN, 0.35), width=0.6)
    c.arrow((t, y0 - r - 0.05), (t, r + 0.05), color=GRAIN, width=3.2)
    for s in (-1, 1):
        c.arrow((t + s * 0.62 * W, y0 + HIGH * W - r - 0.05), (t + s * W, r + 0.08), color=GRAIN, width=0.5, dash="dashed")
    c.text((t + 2.8, y0 + 3.0), "the needle", pos="right")
    c.text((t + 1.9, y0 + 1.35), "atoms further back:", pos="right")
    c.text((t + 1.9, y0 + 0.9), "1/100 of the current each", pos="right")
    c.text((t - 2.0, y0 + 0.75), "the last atom", pos="left")
    c.segment((t - 1.95, y0 + 0.7), (t - r, y0 + 0.1), width=0.6)
    c.text((8.0, 1.6), "the gap", pos="right")
    c.text((8.0, y0 - 0.62), "the way of the tip", pos="right", color=MARK)
    c.text((5.5, -1.75), "atoms of the surface")
