"""F3, Chapter 8, fig:two-argon-from-the-gap. The share of argon from the weighings and from the composition of air."""

from _f3_08 import AIR, GAP, IN_AIR, SHARE, U_SHARE

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


@figure("f3-08-argon-from-the-gap", size=(WIDE, 1.45), aspect="auto", kind="graph",
        alt="An axis from 1.00 to 1.25 percent of argon. The value from the weighings is 1.09 with a bar of 0.05 to each side. The "
            "value of dry air without oxygen is 1.18, to the right of the bar.")
def argon_from_the_gap(c):
    f = ph.Frame(c, (0.82, 1.26), (0, 3))
    c.path([f(1.0, 0), f(1.25, 0)], width=0.8)
    for k in range(6):
        t = 1.0 + 0.05 * k
        c.tick(f(t, 0))
        c.text(f(t, 0), f"{t:.2f}", pos="below", gap=3)
    c.text(f(1.125, -1.35), "argon in the nitrogen from air, percent of the particles", pos="center")
    ph.errorbars(c, [f(100 * SHARE, 2.0)[0]], [f(100 * SHARE, 2.0)[1]], xerr=[f(100 * U_SHARE, 0)[0] - f(0, 0)[0]], color=GAP, r=2.4)
    c.point(f(100 * IN_AIR, 0.9), color=AIR, r=2.6)
    c.text(f(0.99, 2.0), "from the weighings", pos="left", color=GAP)
    c.text(f(0.99, 0.9), "from the air of today", pos="left", color=AIR)
