"""P1, Chapter 1, fig:ato-perrin-levels. The numbers of Perrin at four heights as dots in four equal windows."""

import math
import random

from _p1_01 import COLUMN, GRAIN

from chb.figlib import FULL, figure


@figure("p1-01-perrin-levels", size=(FULL, 1.95), kind="graph",
        alt="Four equal squares with orange dots at random places: 100 dots at the height 5 micrometres, 47 at 35, 23 at "
            "65 and 12 at 95 micrometres.")
def levels(c):
    w, r = 2.9, 0.075
    for k, (y, n) in enumerate(COLUMN):
        x0, rnd, at = k * (w + 0.45), random.Random(20 + k), []
        c.path([(x0, 0), (x0 + w, 0), (x0 + w, w), (x0, w)], closed=True, width=0.8)
        while len(at) < round(n):
            p = (x0 + 0.13 + (w - 0.26) * rnd.random(), 0.13 + (w - 0.26) * rnd.random())
            if all(math.dist(p, q) > 2.2 * r for q in at):
                at.append(p)
                c.circle(p, r, fill=GRAIN, color=None)
        c.text((x0 + w / 2, w + 0.35), f"{y + 5} µm")
        c.text((x0 + w / 2, -0.4), str(n))
