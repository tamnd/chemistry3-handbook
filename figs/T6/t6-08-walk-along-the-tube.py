"""T6, Chapter 8, Section 3. Eighty molecules, a slice that spreads while it moves."""

import math
import random

from _t6 import A, TUBE, page, says, tint, words
from _t6_08 import FULL, figure

H = 2.75
RNG = random.Random(8)
STEP = 0.17                                              # width of the slice after one length of tube, in lengths


def crowd(way):
    z = [RNG.gauss(0, 1) for _ in range(80)]
    m = sum(z) / 80
    s = math.sqrt(sum((v - m) ** 2 for v in z) / 80)
    return [(way + STEP * math.sqrt(way) * (v - m) / s, RNG.uniform(-0.85, 0.85)) for v in z]


@figure("t6-08-walk-along-the-tube", size=(FULL, H), kind="particles",
        alt="Three pictures of one long tube with eighty molecules in it. At the start they stand in one thin slice. After one length they form a cloud, narrow and dense. After four lengths the cloud is twice as wide and thinner. Bars over the clouds show the widths, one and two.")
def way(c):
    page(c, FULL, H)
    x0, unit = 1.55, 2.35
    for k, d in enumerate((0, 1, 4)):
        y = 5.55 - 1.75 * k
        c.path([(x0 - 0.45, y - 0.47), (13.1, y - 0.47), (13.1, y + 0.47), (x0 - 0.45, y + 0.47)], closed=True, color=None, width=0, fill=tint(TUBE, 0.93))
        for s in (-1, 1):
            c.segment((x0 - 0.45, y + s * 0.47), (13.1, y + s * 0.47), color=TUBE, width=1.8)
        words(c, 0.5, y, ["start", "$d$", "$4d$"][k])
        pts = crowd(d) if d else [(RNG.uniform(-0.02, 0.02), -0.85 + 1.7 * i / 79) for i in range(80)]
        for u, v in pts:
            c.circle((x0 + unit * u, y + 0.44 * v), 0.05, fill=A, color=A, width=0.3)
        if d:
            s = STEP * math.sqrt(d) * unit
            m = x0 + unit * d
            c.path([(m - s, y + 0.68), (m + s, y + 0.68)], color="ink", width=1.4)
            for q in (-1, 1):
                c.segment((m + q * s, y + 0.59), (m + q * s, y + 0.77), color="ink", width=1.4)
            words(c, m + s + 0.2, y + 0.72, "width 1" if d == 1 else "width 2", pos="right")
    c.arrow((9.2, 6.45), (11.2, 6.45), color="ink", width=1.4)
    words(c, 9.1, 6.45, "the stream", pos="left", colour="mutedtext")
    says(c, 13.3, 0.4, "computed with random steps; the eddies are not drawn")
