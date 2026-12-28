"""T6, Chapter 2, fig:rfd-points-from-a-tank. Six rates from six flows through a tank of 2.0 L, on axes with powers of ten. The slope is the order."""

import math

from _t6 import GREY, TANK, curve, mol, page, plot, ring, says, words
from _t6_02 import TWO, line, same
from _vessels import tank

from chb.figlib import FULL, figure


@figure("t6-02-points-from-a-tank", size=(FULL, 3.4), kind="graph",
        alt="Rate against outlet concentration, both on axes that count in factors. Six open rings lie on a straight line that "
            "rises by two steps of ten for one. The rates go from 0.0015 to 0.015 and the concentrations from 0.27 to 0.85 mol/L.")
def views(c):
    page(c, FULL, 3.4)
    rows = [(10, 0.85), (20, 0.77), (50, 0.62), (100, 0.50), (200, 0.39), (500, 0.27)]
    pts = [(math.log10(v), math.log10((1 - v) / t)) for t, v in rows]
    s, foot, _ = line(pts)
    same(s, 2.0, 1)
    xt = (0.2, 0.3, 0.5, 1.0)
    yt = (0.001, 0.002, 0.005, 0.01, 0.02)
    L = math.log10
    at = plot(c, (2.2, 1.5, 12.4, 7.0), (L(0.2), 0), (L(0.001), L(0.02)), [L(v) for v in xt], [L(v) for v in yt], "concentration in the tank, mol/L", "rate, mol/(L min)", tick=lambda u: f"{10 ** u:.1f}", ytick=lambda v: f"{10 ** v:.3f}")
    curve(c, at, lambda u: foot + s * u, L(0.235), L(0.97), colour=TWO, width=1.5)
    for u, v in pts:
        ring(c, *at(u, v), colour=TANK)
    u0, u1 = L(0.42), L(0.62)
    p, q = at(u0, foot + s * u0), at(u1, foot + s * u1)
    c.path([(p[0] + 0.25, p[1] - 0.1), (q[0], p[1] - 0.1), (q[0], q[1] - 0.25)], color=GREY, width=1.0)
    words(c, (p[0] + q[0]) / 2, p[1] - 0.38, "1", colour="mutedtext")
    words(c, q[0] + 0.12, (p[1] + q[1]) / 2, "2", pos="right", colour="mutedtext")
    words(c, *at(L(0.23), L(0.0125)), "the slope is the order: 2", pos="right", colour=TWO)
    says(c, 13.2, 0.35, "invented outlets")
