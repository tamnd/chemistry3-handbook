"""P1, Chapter 13, fig:gas-energy-shares. The energies of the meetings at 298 and 308 K, with the share above 10 kJ/mol."""

import math

from _p1_13 import AIR, PUSH, tint
from _p1_13_law import R

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

COLD, WARM = R * 298.15 / 1000, R * 308.15 / 1000       # kJ/mol
CUT = 10.0
assert (round(COLD, 2), round(100 * math.exp(-CUT / COLD), 2), round(100 * math.exp(-CUT / WARM), 2)) == (2.48, 1.77, 2.02)


def share(e, rt):
    """The part of the meetings for each kJ/mol at the energy e."""
    return math.exp(-e / rt) / rt


# a second way: two balls with the speeds of Maxwell; the energy along the line of centres of the pairs that meet
def _by_speed(cut, rt, n=20000):
    """The share by a sum over the speed u at which two balls run at each other: the rate goes with u, times exp(-u^2/2)."""
    us = [(i + 0.5) * 10 / n for i in range(n)]
    w = [u * math.exp(-u * u / 2) for u in us]
    return sum(k for u, k in zip(us, w, strict=True) if rt * u * u / 2 > cut) / sum(w)


assert abs(_by_speed(CUT, COLD) / math.exp(-CUT / COLD) - 1) < 2e-3


@figure("p1-13-energy-shares", size=(FULL, 2.6), kind="graph",
        alt="The share of the meetings against their energy at 298 and at 308 kelvin. Both curves fall from the left and "
            "nearly cover each other. The part above 10 kilojoule per mole is shaded, and beside it drawn twenty times as "
            "high: there the curve for 308 kelvin lies above the other one.")
def energy_shares(c):
    f = ph.Frame(c, (0, 20), (0, 0.42), box=(0, 0, 15, 5.4))
    f.axes("E", "", "kJ/mol", "", [0, 5, 10, 15, 20], [0, 0.1, 0.2, 0.3, 0.4], grid=False)
    e = [CUT + 0.1 * i for i in range(101)]
    for rt, colour in ((WARM, tint(PUSH, 0.6)), (COLD, tint(AIR, 0.7))):
        c.path([f(CUT, 0), *f.pts(e, [20 * share(a, rt) for a in e]), f(20, 0)], color=None, fill=colour, closed=True)
    for rt, colour, dash in ((COLD, AIR, "solid"), (WARM, PUSH, "dashed")):
        f.curve(lambda a, rt=rt: share(a, rt), 0, 20, color=colour, dash=dash, width=1.3)
        f.curve(lambda a, rt=rt: 20 * share(a, rt), CUT, 20, color=colour, dash=dash, width=1.3)
    c.segment(f(CUT, 0), f(CUT, 0.25), width=0.8)
    c.text(f(0, 0.455), "share of the meetings for each kJ/mol", pos="right")
    c.text(f(10.4, 0.24), "from here twenty times as high", pos="right", size="footnotesize")
    c.text(f(3.2, 0.2), "298 K and 308 K", size="footnotesize", pos="right")
    c.text(f(12.5, 0.1), "308 K", color=PUSH, size="footnotesize", pos="right")
    c.text(f(10.2, 0.028), "298 K", color=AIR, size="footnotesize", pos="right")
