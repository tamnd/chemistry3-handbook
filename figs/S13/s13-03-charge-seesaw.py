"""S13, Chapter 3, fig:zed-charge-seesaw. Protons and electrons on a seesaw, for a sodium ion and a chloride ion."""

import math

from _s13 import page
from _s13_03 import ball

from chb.figlib import FULL, figure, tint


@figure("s13-03-charge-seesaw", size=(FULL, 2.0), kind="drawing",
        alt=("Two seesaws. On the left one lie 11 plus against 10 minus, and it leans to the side of the plus: the charge is plus 1, "
             "Na plus. On the right one lie 17 plus against 18 minus, and it leans to the side of the minus: the charge is minus 1, "
             "Cl minus."))
def seesaw(c):
    page(c, FULL, 2.0)
    for x, p, e, name in ((3.4, 11, 10, r"$\mathrm{Na^+}$"), (10.1, 17, 18, r"$\mathrm{Cl^-}$")):
        lean = 0.1 if p > e else -0.1       # radians, up on the side that has less
        u, v = (math.cos(lean), math.sin(lean)), (-math.sin(lean), math.cos(lean))
        y = 2.1
        c.segment((x - 2.9 * u[0], y - 2.9 * u[1]), (x + 2.9 * u[0], y + 2.9 * u[1]), color="ink", width=2.0)
        c.polygon([(x, y - 0.03), (x - 0.35, 1.35), (x + 0.35, 1.35)], color="ink", width=0.8, fill=tint("#6B7280", 0.7))
        for kind, n, side in (("p", p, -1), ("e", e, 1)):
            for k in range(n):
                s, t = side * (0.6 + 0.38 * (k % 6)), 0.22 + 0.38 * (k // 6)
                ball(c, kind, x + s * u[0] + t * v[0], y + s * u[1] + t * v[1], 0.17)
        charge = p - e
        c.text((x, 0.85), name, pos="center")
        c.text((x, 0.3), f"{p} − {e} = {'+' if charge > 0 else '−'}{abs(charge)}", pos="center", size="footnotesize", color="mutedtext")
