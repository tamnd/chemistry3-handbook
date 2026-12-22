"""F1, Chapter 12, fig:apx-prob-steps. The steps as a path between the curve and the diagonal, for two shares."""

import math

from _f1_12 import EXACT, SHORT

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

def path(f, x, n):
    """The path of n steps from x, all in parts of c, for an acid with the share f."""
    k = f * f / (1 - f)
    pts, vals = [(x, x)], [x]
    for _ in range(n):
        if x > 1:
            break
        y = math.sqrt(k * (1 - x))
        pts += [(x, y), (y, y)]
        vals.append(y)
        x = y
    return pts, vals


A, VA = path(0.5, math.sqrt(0.5), 7)
B, VB = path(0.8, 0.78, 4)
assert [round(v, 2) for v in VA[:5]] == [0.71, 0.38, 0.56, 0.47, 0.51] and [round(v, 2) for v in VB] == [0.78, 0.84, 0.72, 0.95, 0.40]


@figure("f1-12-prob-steps", size=(FULL, 3.0), kind="graph",
        alt="Two square graphs with a rising diagonal and a falling curve. For 50 percent split the path starts at 0.71 and winds inwards to the "
            "crossing at 0.5. For 80 percent split it starts at 0.78, close to the crossing at 0.8, and winds outwards.")
def prob_steps(c):
    for i, (share, pts, lo, hi, ticks) in enumerate(((0.5, A, 0.3, 0.9, (0.4, 0.6, 0.8)), (0.8, B, 0.35, 1.05, (0.4, 0.6, 0.8, 1.0)))):
        x0 = 11.4 * i
        f = ph.Frame(c, (lo, hi), (lo, hi), box=(x0, 0, x0 + 9.0, 9.0))
        f.axes("", "", "", "", xticks=ticks, yticks=ticks, over=0.25)
        k = share * share / (1 - share)
        c.segment(f(lo, lo), f(hi, hi), color="muted", width=1.2)
        c.curve([f(x, y) for x, y in ((v, math.sqrt(k * (1 - v))) for v in (lo + (min(hi, 1) - lo) * j / 400 for j in range(401))) if lo <= y <= hi],
                color=EXACT, width=1.9)
        c.path([f(*p) for p in pts], color=SHORT, width=1.1)
        c.points([f(*pts[0])], color=SHORT, r=3.0)
        c.text((x0 + 0.2, 9.8), f"{100 * share:.0f} \\% split", pos="right", gap=0, color=EXACT)
        c.label((x0 + 9.4, 0), "x", pos="right", gap=0)
