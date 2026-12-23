"""O1, Chapter 8, fig:sub-problem-seven. The logarithm of the angle of the run 7 of Hughes and co-authors (1935) against the time."""

import math

import numpy as np
from _o1_08 import CENTRE, page, table, words

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

ROWS = [(float(r["seconds"]), math.log(float(r["degrees"]))) for r in table("hughes-1935", "runs") if r["experiment"] == "7"]
SLOPE = -np.polyfit(*zip(*ROWS, strict=True), 1)[0]
assert len(ROWS) == 10 and round(1e4 * SLOPE, 2) == 1.49


@figure("o1-08-problem-run-seven", size=(WIDE, 2.5), kind="graph",
        alt="A graph of ln of the angle against the time from 0 to 10 thousand seconds. Ten points fall on a straight line from 0.59 at the start to -0.87 at 9794 seconds.")
def run_seven(c):
    page(c, WIDE, 2.5)
    f = ph.Frame(c, (0, 10000), (-1, 0.75), box=(1.25, 1.15, 10.0, 5.45))
    for v in (-1, -0.5, 0, 0.5):
        c.segment(f(0, v), f(10000, v), color="light", width=0.6)
        c.text((1.1, f(0, v)[1]), "$%g$" % v, pos="left", gap=0)
    for t in range(0, 10001, 2000):
        c.segment(f(t, -1), f(t, -1) + [0, -0.08], color="ink", width=0.8)
        c.text(f(t, -1) + np.array([0, -0.36]), "$%s$" % (f"{t:,}".replace(",", "{,}") if t >= 10000 else t))
    c.path([(1.25, 5.6), (1.25, 1.15), (10.2, 1.15)], color="ink", width=0.8)
    for p in ROWS:
        c.circle(f(*p), 0.11, fill=CENTRE, color="white", width=0.5)
    words(c, 1.4, 5.95, "ln of the angle", "mutedtext", "right")
    words(c, 5.6, 0.25, "time in s", "mutedtext")
