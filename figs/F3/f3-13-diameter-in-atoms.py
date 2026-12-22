"""F3, Chapter 13, fig:con-diameter-in-atoms. The uncertainty of the width beside two atoms of silicon."""

import math

from _f3_13 import DOUBT, EDGE, READ, U_WIDE, tint

from chb.figlib import FULL, figure

BOND = EDGE * math.sqrt(3) / 4 / 1000          # nm, between neighbours
assert f"{BOND:.3f}" == "0.235" and f"{U_WIDE:.2f}" == "0.22"


@figure("f3-13-diameter-in-atoms", size=(FULL, 1.75), kind="drawing",
        alt="Two atoms of silicon as large circles whose centres are 0.235 nanometres apart. Beside them a violet bar of 0.22 nanometres, "
            "which is a little shorter: the uncertainty of the mean width of the ball.")
def diameter_in_atoms(c):
    s, y = 9.5, 2.0                            # cm for one nanometre
    a, b = (2.0, y), (2.0 + s * BOND, y)
    for p in (a, b):
        c.circle(p, s * 0.111, fill=tint(READ, 0.45), color=READ, width=1.0)
        c.point(p, color="ink", r=1.6)
        c.path([p, (p[0], 0.45)], color="muted", width=0.5, dash="dashed")
    m = (a[0] + b[0]) / 2
    c.arrow((m, 0.45), (a[0], 0.45), width=0.8)
    c.arrow((m, 0.45), (b[0], 0.45), width=0.8)
    c.text((m, 0.08), "0.235 nm", pos="center")
    c.text((m, 3.45), "two neighbours in the crystal", pos="center")
    x0 = 8.6
    c.polygon([(x0, y - 0.22), (x0 + s * U_WIDE, y - 0.22), (x0 + s * U_WIDE, y + 0.22), (x0, y + 0.22)], fill=tint(DOUBT, 0.3), color=DOUBT, width=1.0)
    c.text((x0 + s * U_WIDE / 2, y - 0.65), "0.22 nm", pos="center", color=DOUBT)
    c.text((x0 + s * U_WIDE / 2, 3.45), "uncertainty of the mean width", pos="center", color=DOUBT)
    c.text((x0 + s * U_WIDE / 2, 0.08), "of a ball 93,723,720 nm wide", pos="center")
