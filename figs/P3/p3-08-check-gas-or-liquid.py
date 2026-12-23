"""P3, Chapter 8, fig:fug-check-map. A dome and four states, by the equation of van der Waals in critical units."""

import math

from _p3_08 import LIQUID, P, page, physics, tint, waals, words

from chb.figlib import FULL, figure

STATES = (("A", 3.75, 0.5), ("B", 1.15, 0.62), ("C", 0.5, 1.15), ("D", 1.7, 1.55))


@figure("p3-08-check-gas-or-liquid", size=(0.9 * FULL, 2.9), aspect="auto", kind="graph",
        alt="Pressure against volume with a dome. The line of the critical temperature touches the top of the dome. A lies right of the dome and under this line, B lies under the "
            "dome, C lies left of the dome under the line, and D lies above the line.")
def check(c):
    page(c, 0.9 * FULL, 2.9)
    f = physics.Frame(c, (math.log(0.4), math.log(8)), (0.3, 1.9), box=(0.9, 0.9, 11.3, 6.6))
    f.axes("", "", "", "", xticks=(), yticks=(), grid=False)
    rows = [waals(0.79 + 0.0099 * k) for k in range(21)] + [waals(q) for q in (0.992, 0.996, 0.9988)] + [(1.0, 1.0, 1.0, 1.0)]
    dome = [(r[1], r[0]) for r in rows] + [(r[3], r[0]) for r in rows[::-1]]
    pts = [tuple(f(math.log(v), p)) for v, p in dome]
    c.path([*pts, (pts[-1][0], 0.9), (pts[0][0], 0.9)], closed=True, fill=tint(LIQUID, 0.55), color=None)
    c.path(pts, color="ink", width=1.2, dash="dashed")
    vs = [math.exp(math.log(0.5) + k * (math.log(8) - math.log(0.5)) / 300) for k in range(301)]
    c.path([tuple(f(math.log(v), P(v, 1))) for v in vs if 0.3 <= P(v, 1) <= 1.9], color="#B45309", width=1.6)
    for name, v, p in STATES:
        q = f(math.log(v), p)
        if name == "A":                          # the strip between the dome and the line is narrow: a dot there and the letter outside
            c.circle(tuple(q), 0.07, n=30, fill="ink", color=None)
            c.segment(tuple(q), (q[0] + 0.55, q[1] + 1.35), color="ink", width=0.8)
            q = (q[0] + 0.65, q[1] + 1.6)
        c.circle(tuple(q), 0.25, n=40, fill="white", color="ink", width=1.0)
        words(c, q[0], q[1], name)
    assert P(3.75, 1) > 0.53 and all(a[3] < 3.7 for a in rows if a[0] > 0.48)
    assert P(1.7, 1) < 1.55 and P(0.55, 1) > 1.15
    words(c, *f(math.log(2.45), 0.95), r"$T_\mathrm{c}$", "#B45309")
    words(c, 0.2, 7.0, "pressure", "mutedtext", pos="right")
    words(c, 6.1, 0.4, "volume")
