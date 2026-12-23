"""O1, Chapter 8, fig:sub-problem-line. Five made-up rate constants against the amount of a partner, for a problem."""

import numpy as np
from _o1_08 import CENTRE, page, words

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

POINTS = ((0.05, 2.8), (0.10, 3.4), (0.20, 5.1), (0.30, 6.4), (0.40, 8.1))


@figure("o1-08-problem-line-of-data", size=(WIDE, 2.4), kind="graph",
        alt="A graph of a rate constant in 10 to the minus 5 per second against the amount of the partner in mol/L. Five points rise almost on a line, from 2.8 at 0.05 to 8.1 at 0.40. No line is drawn.")
def line_of_data(c):
    page(c, WIDE, 2.4)
    f = ph.Frame(c, (0, 0.45), (0, 9), box=(1.1, 1.15, 10.2, 5.2))
    for v in range(0, 10, 3):
        c.segment(f(0, v), f(0.45, v), color="light", width=0.6)
        c.text((0.95, f(0, v)[1]), "$%d$" % v, pos="left", gap=0)
    for v in (0, 0.1, 0.2, 0.3, 0.4):
        c.segment(f(v, 0), f(v, 0) + [0, -0.08], color="ink", width=0.8)
        c.text(f(v, 0) + np.array([0, -0.36]), "$%g$" % v)
    c.path([(1.1, 5.35), (1.1, 1.15), (10.35, 1.15)], color="ink", width=0.8)
    for p in POINTS:
        c.circle(f(*p), 0.11, fill=CENTRE, color="white", width=0.5)
    words(c, 1.0, 5.75, "rate constant in $10^{-5}$ 1/s", "mutedtext", "right")
    words(c, 5.65, 0.25, "partner in mol/L", "mutedtext")
