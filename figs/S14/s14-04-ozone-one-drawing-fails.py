"""S14, Chapter 4, fig:shr-ozone-one-drawing-fails. The Lewis structure of ozone, and the two measured lengths."""

import math

from _s14_04 import BAD, MARK, OZONE, draw, page, symbol, words
from chb.figlib import FULL, figure

LONG = 127.8                                       # pm, both bonds, data/P1/bond-lengths-18
ANGLE = 116.8                                      # degrees, the same record of refs/nistgeometry2022
K = 0.0135                                         # cm in the drawing for 1 pm


@figure("s14-04-ozone-one-drawing-fails", size=(FULL, 1.75), kind="drawing",
        alt="Left, the drawing of ozone with one line on the left side and two lines on the right side, and the words long and short. "
            "Right, the measured molecule: both distances are 127.8 pm.")
def ozone(c):
    page(c, FULL, 1.75)
    a = draw(c, OZONE, (1.7, 1.75), bond=1.35, angles={1: [90]})
    for i, j, t, s in ((0, 1, "long?", -1), (1, 2, "short?", 1)):
        words(c, ((a[i][0] + a[j][0]) / 2 + 0.55 * s, (a[i][1] + a[j][1]) / 2 + 0.3), t, colour=BAD, size="footnotesize")
    words(c, (a[1][0], 0.4), "what the drawing says", colour="muted", size="footnotesize")
    h = math.radians(ANGLE / 2)
    mid = (10.1, 2.75)
    ends = [(mid[0] + s * K * LONG * math.sin(h), mid[1] - K * LONG * math.cos(h)) for s in (-1, 1)]
    for s, p in zip((-1, 1), ends, strict=True):
        c.segment(mid, p, color="muted", width=1.0)
        n = (s * math.cos(h) * 0.42, math.sin(h) * 0.42)
        q = [(u[0] + n[0], u[1] + n[1]) for u in (mid, p)]
        c.segment(*q, color=MARK, width=1.0)
        for u in q:
            c.segment((u[0] - 0.25 * n[0], u[1] - 0.25 * n[1]), (u[0] + 0.25 * n[0], u[1] + 0.25 * n[1]), color=MARK, width=1.0)
        words(c, ((q[0][0] + q[1][0]) / 2 + 0.75 * s, (q[0][1] + q[1][1]) / 2 + 0.25), f"{LONG} pm", colour=MARK, size="footnotesize")
    for p in (mid, *ends):
        c.circle(p, 0.24, color="muted", fill="white", width=0.8)
        symbol(c, p, "O")
    words(c, (mid[0], 0.4), "what the ruler says", colour="muted", size="footnotesize")
