"""T6, Chapter 5, fig:hys-lab-film-over-s. A ruler laid over the S. Its edge runs from the feed at the bottom to a point 120 K further at the top."""

import math

from _t6 import B, FILL, GREY, REMOVED, STEEL, page, plot, says, tint, words
from _t6_05 import COLD, HOT, RIDGE, ess, hoop

from chb.figlib import FULL, figure


@figure("t6-05-lab-film-over-s", size=(FULL, 3.4), kind="drawing",
        alt="A squared graph with the red S from 260 to 440 kelvins. A pale ruler lies on it, and its lower edge runs from 300 "
            "kelvins at the bottom to 420 kelvins at the top, where the heat is 120. The edge crosses the S at three rings.")
def views(c):
    page(c, FULL, 3.4)
    at = plot(c, (1.5, 1.4, 10.3, 7.27), (260, 440), (0, 120), (260, 280, 300, 320, 340, 360, 380, 400, 420, 440), (0, 20, 40, 60, 80, 100, 120), "temperature of the tank, K", "heat, in K", grid=True)
    a, b = at(300, 0), at(420, 120)
    L = math.dist(a, b)
    ux, uy = (b[0] - a[0]) / L, (b[1] - a[1]) / L
    a, b = (a[0] - 0.1 * ux, a[1] - 0.1 * uy), (b[0] + 0.1 * ux, b[1] + 0.1 * uy)
    c.path([a, b, (b[0] - uy, b[1] + ux), (a[0] - uy, a[1] + ux)], closed=True, color=STEEL, width=1.0, fill=tint(B, 0.75), opacity=0.8, layer=FILL)
    c.segment(a, b, color=REMOVED, width=1.8)
    n = int((math.dist(a, b) - 0.3) / 0.25)
    for k in range(1, n):
        q = (a[0] + (0.15 + 0.25 * k) * ux, a[1] + (0.15 + 0.25 * k) * uy)
        s = 0.24 if k % 4 == 0 else 0.13
        c.segment(q, (q[0] - s * uy, q[1] + s * ux), color=GREY, width=0.6)
    ess(c, at, 260, 440)
    for t in (COLD, RIDGE, HOT):
        hoop(c, at(t, t - 300))
    words(c, 10.7, 6.85, ["top: feed + 120 K"], pos="right", colour=REMOVED)
    words(c, 10.7, 3.2, ["The edge of", "the ruler is", "the line."], pos="right")
    words(c, 10.7, 1.75, ["bottom: the feed"], pos="right", colour=REMOVED)
    says(c, 13.2, 0.35, "computed, an invented tank")
