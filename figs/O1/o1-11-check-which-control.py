"""O1, Chapter 11, fig:cjg-check-control. Three curves of the near share against time for the check question of Section 11.4."""

import math

import numpy as np
from _o1_11 import FAR, FIRST, NEAR, page, words

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

H = 1.9


@figure("o1-11-check-which-control", size=(FULL, H), aspect="auto", kind="graph",
        alt="Three small graphs of the share of the near product against time. A: the curve stays at 80 percent. B: it begins at 80 and falls to 20, and "
            "stays there. C: it begins at 80, falls, and still falls at the edge of the graph.")
def control(c):
    page(c, FULL, H)
    ways = (("A", lambda t: 80.0, NEAR), ("B", lambda t: 20 + 60 * math.exp(-5 * t), FAR), ("C", lambda t: 20 + 60 * math.exp(-0.7 * t), FIRST))
    for k, (name, way, colour) in enumerate(ways):
        x0 = 1.1 + 4.35 * k
        f = ph.Frame(c, (0, 1), (0, 100), box=(x0, 0.95, x0 + 3.3, 4.15))
        c.path([(x0, 4.25), (x0, 0.95), (x0 + 3.4, 0.95)], color="ink", width=0.9)
        for v in (0, 50, 100):
            c.segment(f(0, v), f(0, v) - np.array([0.1, 0]), color="ink", width=0.9)
            words(c, x0 - 0.18, f(0, v)[1], str(v), pos="left")
        ts = np.linspace(0, 1, 80)
        c.path([tuple(f(t, way(t))) for t in ts], color=colour, width=1.8)
        words(c, x0 + 3.1, 3.95, name, "accent")
        words(c, x0 + 1.7, 0.45, "time", "mutedtext")
