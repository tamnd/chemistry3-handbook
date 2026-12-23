"""S13, Chapter 10, fig:tre-how-to-measure-a-size. Two joined chlorine atoms: half the way between the nuclei."""

import math
import random

from _s13 import ELECTRON, PROTON, page

from chb.figlib import WIDE, figure, tint

D = 198.7                              # pm, chlorine gas, NIST Chemistry WebBook (Huber and Herzberg)
assert round(D) == 199 and round(D / 2) == 99


@figure("s13-10-how-to-measure-a-size", size=(WIDE, 2.2), kind="drawing",
        alt="Two clouds of dots that overlap, with a red dot for the nucleus in each. The clouds have no edge. The distance of the two nuclei is 199 picometres. Half of it, 99 "
            "picometres, is the radius of one atom.")
def measure(c):
    page(c, WIDE, 2.2)
    k, y, xs = 0.0135, 3.3, []
    rng = random.Random(4)
    xs = (5.4 - D * k / 2, 5.4 + D * k / 2)
    for x in xs:
        for _ in range(520):
            r, a = abs(rng.gauss(0, 0.85)) + rng.random() * 0.3, rng.random() * 2 * math.pi
            c.circle((x + r * math.cos(a), y + r * math.sin(a)), 0.022, fill=tint(ELECTRON, 0.35), color="none", width=0)
    for x in xs:
        c.circle((x, y), 0.09, fill=PROTON, color="white", width=0.4)
        c.segment((x, y - 0.2), (x, 0.55), color="muted", width=0.6, dash="dashed")
    c.arrow((5.4, 1.35), (xs[0], 1.35), width=0.9)
    c.arrow((5.4, 1.35), (xs[1], 1.35), width=0.9)
    c.text((xs[1] + 0.2, 1.35), "199 pm between the nuclei", pos="right", size="footnotesize")
    c.segment((5.4, 1.6), (5.4, 0.55), color="muted", width=0.6)
    c.arrow((xs[0] + 0.7, 0.7), (xs[0], 0.7), width=1.4)
    c.arrow((xs[0] + 0.6, 0.7), (5.4, 0.7), width=1.4)
    c.text((xs[0] - 0.2, 0.7), "half of it: 99 pm", pos="left", size="footnotesize")
