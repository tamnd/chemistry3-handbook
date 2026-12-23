"""O1, Chapter 8, fig:sub-lab-run-eight. The logarithm of the angle against the time, with the two lines that the first clock foretells."""

import math

import numpy as np
from _o1_08 import CENTRE, EXCHANGE, HAND, WRONG, page, table, words

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ROWS = [r for r in table("hughes-1935", "runs") if r["experiment"] == "8"]
T = [float(r["seconds"]) for r in ROWS]
ANGLE = [float(r["degrees"]) for r in ROWS]
ACTS = sum(EXCHANGE) / len(EXCHANGE) * 1e-5 / (0.1377 * 0.160) * float(ROWS[0]["b_mol_per_l"])       # for each molecule in a second
SLOPE = -np.polyfit(T, np.log(ANGLE), 1)[0]
HALF = math.log(2) / SLOPE
assert len(T) == 9 and round(1e4 * ACTS, 2) == 2.48 and round(1e4 * SLOPE, 2) == 4.67 and round(HALF, -1) == 1480


@figure("o1-08-lab-run-eight", size=(FULL, 2.9), kind="graph",
        alt="A graph of ln of the angle against the time in seconds, with nine points that fall on a straight line from 0.39 at the start to -2.12 at 5360 seconds. Two dashed "
            "lines start at the same place. The one for turned coins is steep and runs through the points, or a little below them. The one for thrown coins falls half as fast and ends at -0.94, far "
            "above the points. A mark shows that half of the rotation is gone at 1480 seconds.")
def run_eight(c):
    page(c, FULL, 2.9)
    f = ph.Frame(c, (0, 6000), (-2.5, 0.5), box=(1.35, 1.15, 10.2, 6.75))
    for v in np.arange(-2.5, 0.51, 0.5):
        c.segment(f(0, v), f(6000, v), color="light", width=0.6)
        c.text((1.2, f(0, v)[1]), "$%g$" % v, pos="left", gap=0)
    for t in range(0, 6001, 1000):
        c.segment(f(t, -2.5), f(t, -2.5) + [0, -0.08], color="ink", width=0.8)
        c.text(f(t, -2.5) + np.array([0, -0.36]), "$%d$" % t)
    c.path([(1.35, 6.9), (1.35, 1.15), (10.35, 1.15)], color="ink", width=0.8)
    start = math.log(ANGLE[0])
    for part, colour, text in ((2, HAND, ("turned coins:", "each act turns")), (1, WRONG, ("thrown coins:", "half of the acts turn"))):
        end = (5500, start - part * ACTS * 5500)
        c.segment(f(0, start), f(*end), color=colour, width=1.1, dash="dashed")
        x, y = f(*end)
        words(c, x + 0.25, y + 0.23 + 0.3 * (part == 2), text[0], colour, "right")
        words(c, x + 0.25, y - 0.2 + 0.3 * (part == 2), text[1], colour, "right")
    half = f(HALF, start - math.log(2))
    c.path([f(0, start - math.log(2)), half, f(HALF, -2.5)], color="muted", width=0.8, dash="dotted")
    words(c, half[0] + 0.15, 1.5, r"half is gone after 1480 s", "mutedtext", "right")
    for t, a in zip(T, ANGLE, strict=True):
        c.circle(f(t, math.log(a)), 0.11, fill=CENTRE, color="white", width=0.5)
    words(c, 1.55, 7.05, "ln of the angle", "mutedtext", "right")
    words(c, 5.8, 0.25, "time in s", "mutedtext")
