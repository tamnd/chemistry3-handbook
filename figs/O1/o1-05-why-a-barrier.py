"""O1, Chapter 5, fig:trn-why-a-barrier. The three effects that chemists name for the hill of ethane."""

import math

import numpy as np
from _o1_05 import CENTRE, COLD, DEAR, page, tint, words

from chb.figlib import FULL, figure

COLOURS = "real"
HIGH = 2.2


def lobe(c, p, d, length, width, colour):
    """A drop with its point at p, along the unit vector d: a bond that is rich in electrons."""
    d, n = np.asarray(d, float), np.array([-d[1], d[0]])
    t = np.linspace(0, 2 * math.pi, 60)
    pts = [np.asarray(p, float) + length * (1 - math.cos(a)) / 2 * d + width * math.sin(a) * math.sin(a / 2) ** 2 * n for a in t]
    c.path(pts, closed=True, fill=tint(colour, 0.55), color=colour, width=0.7)


@figure("o1-05-why-a-barrier", size=(FULL, HIGH), aspect="auto", kind="drawing",
        alt="Three drawings of ethane from the side. In the first, two bonds that hide each other push each other away. In the "
            "second, a bond on one side of the staggered shape shares its electrons with the empty place behind the bond "
            "opposite to it. In the third, the spheres of two hydrogen atoms that hide each other overlap a little.")
def why_a_barrier(c):
    page(c, FULL, HIGH)
    for k, (first, second) in enumerate((("two hidden bonds", "push each other"), ("two opposite bonds", "share electrons"),
                                         ("two hidden atoms", "have little space"))):
        x = 2.15 + 4.42 * k
        a, b = np.array([x - 0.75, 2.9]), np.array([x + 0.75, 2.9])
        t = math.radians(109.47)
        up_a, up_b = np.array([math.cos(t), math.sin(t)]), np.array([-math.cos(t), math.sin(t)])
        down = up_b * (1, -1)
        if k == 0:
            for p, d in ((a, up_a), (b, up_b)):
                lobe(c, p, d, 1.5, 0.42, DEAR)
            for s in (1, -1):
                c.arrow((x + 0.1 * s, 3.95), (x + 0.55 * s, 3.95), color=DEAR, width=1.2)
            tips = ((a, up_a), (b, up_b))
        elif k == 1:
            lobe(c, a, up_a, 1.5, 0.42, CENTRE)
            lobe(c, b, -down, 0.85, 0.3, COLD)
            s = np.linspace(0, 1, 30)[:, None]
            c.path((1 - s) ** 2 * [x - 0.95, 4.2] + 2 * s * (1 - s) * [x + 0.1, 4.95] + s ** 2 * [x + 0.48, 3.8], color=CENTRE, width=1.2,
                   arrow="->")
            tips = ((a, up_a), (b, down))
        else:
            tips = ((a, up_a), (b, up_b))
        c.segment(a, b, color="ink", width=1.4)
        for p, d in tips:
            c.segment(p, p + 1.09 * d, color="ink", width=1.4)
            if k == 2:
                c.circle(p + 1.09 * d, 1.20, color=DEAR, fill=tint(DEAR, 0.8), width=0.8, layer=0)
            c.circle(p + 1.09 * d, 0.17, color="ink", fill="white", width=0.9)
        for p in (a, b):
            c.circle(p, 0.25, color="ink", fill="#41444B", width=0.9)
        words(c, x, 0.95, first)
        words(c, x, 0.45, second)
