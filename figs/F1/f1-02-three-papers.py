"""F1, Chapter 2, fig:lgs-three-papers. Three laws as curves, and each on the axes that make it straight."""

import math

from _f1_02 import BLUE, GREEN, RED, VIOLET

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

LAWS = (
    ("a decay or a growth", r"y = a\,\mathrm{e}^{bx}", lambda x: 0.95 * math.exp(-2.6 * x), (0, 1), lambda x: x, "x", "b", GREEN),
    ("a power", r"y = a\,x^n", lambda x: 0.95 * x ** 1.5, (0.1, 1), math.log, r"\ln x", "n", BLUE),
    ("a law of heat", r"y = a\,\mathrm{e}^{-B/T}", lambda x: 6 * math.exp(-1.9 / x), (0.45, 1), lambda x: 1 / x, "1/T", "-B", VIOLET),
)


@figure("f1-02-three-papers", size=(FULL, 3.2), kind="graph",
        alt="Six small graphs in two rows. Above are three curves: one that falls, one that rises from zero, and one that rises steeply with the "
            "temperature. Below each is a straight line of ln y: against x with the slope b, against ln x with the slope n, and against 1/T "
            "with the slope minus B.")
def three_papers(c):
    for i, (name, law, fn, (a, b), at, axis, slope, colour) in enumerate(LAWS):
        x0 = 7.3 * i
        f = ph.Frame(c, (0, 1.05), (0, 1.05), box=(x0, 6.4, x0 + 4.9, 10.6))
        f.axes("T" if i == 2 else "x", "y", "", "", xticks=(), yticks=(), over=0.2)
        c.curve(f.fn(fn, 0.12 if i == 2 else 0, 1, n=200), color=colour, width=1.8)
        c.text((x0 + 2.45, 12.0), name, pos="center")
        c.label((x0 + 2.45, 5.35), law, pos="center", color=colour)
        pts = [(at(a + (b - a) * k / 40), math.log(fn(a + (b - a) * k / 40))) for k in range(41)]
        (u0, v0), (u1, v1) = pts[0], pts[-1]
        assert all(abs(v - v0 - (v1 - v0) * (u - u0) / (u1 - u0)) < 1e-9 for u, v in pts)            # a straight line
        lo, hi, bottom, top = min(u0, u1), max(u0, u1), min(v0, v1), max(v0, v1)
        g = ph.Frame(c, (lo - 0.08 * (hi - lo), hi + 0.08 * (hi - lo)), (bottom - 0.12 * (top - bottom), top + 0.12 * (top - bottom)),
                     box=(x0, 0, x0 + 4.9, 4.0))
        g.axes(axis, r"\ln y", "", "", xticks=(), yticks=(), over=0.2)
        c.path([g(u0, v0), g(u1, v1)], color=colour, width=1.8)
        rise = (v1 - v0) / (u1 - u0)
        p, q = lo + 0.40 * (hi - lo), lo + 0.72 * (hi - lo)
        yp, yq = v0 + rise * (p - u0), v0 + rise * (q - u0)
        c.path([g(p, yp), g(q, yp), g(q, yq)], color=RED, width=0.9)
        c.label(g(q, (yp + yq) / 2), rf"\text{{slope }}{slope}", pos="right", gap=3, color=RED, size="footnotesize")
