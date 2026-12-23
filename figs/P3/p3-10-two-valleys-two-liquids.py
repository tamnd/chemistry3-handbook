"""P3, Chapter 10, fig:mix-two-valleys-two-liquids. The curve of G with a hump, and the common tangent."""

import math

from _p3 import GIBBS, page
from _p3_10 import FIRST, SECOND, ball, lines, pl

from chb.figlib import FULL, figure, tint

H = 3.0
OMEGA = 2.5


def g(x):
    return sum(z * math.log(z) for z in (x, 1 - x) if z > 0) + OMEGA * x * (1 - x)


LOW, HIGH = 1e-6, 0.4
for _ in range(60):
    MID = (LOW + HIGH) / 2
    LOW, HIGH = (MID, HIGH) if math.log(MID / (1 - MID)) + OMEGA * (1 - 2 * MID) < 0 else (LOW, MID)
EDGE = (LOW + HIGH) / 2
assert round(EDGE, 3) == 0.145


@figure("p3-10-two-valleys-two-liquids", size=(FULL, H), kind="graph",
        alt="The Gibbs energy of mixing against the mole fraction of A. The curve has two valleys, at 0.145 and 0.855, and a hump "
            "between them. A straight line touches both valleys from below. A point M stands on the hump above the line. A glass "
            "beside it has two layers, one with little A and one with much A.")
def two_valleys(c):
    page(c, FULL, H)
    f = pl.Frame(c, (0, 1), (-0.15, 0.0), box=(1.2, 0.9, 9.4, 6.6))
    f.axes(r"x_{\mathrm{A}}", r"\Delta_{\mathrm{mix}}G_{\mathrm{m}}/RT", xticks=(0, 0.145, 0.5, 0.855, 1), yticks=(-0.15, -0.1, -0.05, 0))
    f.curve(g, color=GIBBS, n=600)
    c.segment(f(EDGE - 0.09, g(EDGE)), f(1 - EDGE + 0.09, g(EDGE)), color="ink", width=0.9, dash="dashed")
    for x, colour in ((EDGE, SECOND), (1 - EDGE, FIRST)):
        c.segment(f(x, -0.15), f(x, g(x)), color=colour, width=0.7, dash="dashed")
        c.points([f(x, g(x))], r=2.8, color=colour)
    c.points([f(0.5, g(0.5))], r=2.8, color="ink")
    c.text(f(0.5, g(0.5)) + (0, 0.12), "M", pos="above")
    c.arrow(f(0.5, g(0.5)) + (0, -0.12), f(0.5, g(EDGE)) + (0, 0.05), color="ink", width=0.9)
    c.text(f(0.5, g(EDGE)) + (0, -0.1), "the two layers together", pos="below")
    x0, y0, w = 10.5, 2.2, 1.9
    c.path([(x0, y0), (x0 + w, y0), (x0 + w, y0 + 1.5), (x0, y0 + 1.5)], color=None, closed=True, fill=tint(FIRST, 0.75))
    c.path([(x0, y0 + 1.5), (x0 + w, y0 + 1.5), (x0 + w, y0 + 3), (x0, y0 + 3)], color=None, closed=True, fill=tint(SECOND, 0.75))
    c.path([(x0, y0 + 3.6), (x0, y0), (x0 + w, y0), (x0 + w, y0 + 3.6)], width=1.0)
    c.segment((x0, y0 + 1.5), (x0 + w, y0 + 1.5), width=0.6)
    for k, (a, b) in enumerate(((0.3, 0.35), (0.95, 0.3), (1.55, 0.45), (0.45, 1.0), (1.1, 0.95), (1.6, 1.15))):
        ball(c, (x0 + a, y0 + b), SECOND if k == 4 else FIRST, 0.15)
        ball(c, (x0 + a, y0 + 1.55 + b), FIRST if k == 1 else SECOND, 0.15)
    lines(c, (x0 + w / 2, 1.35), ("little A above,", "much A below"), size="footnotesize")
