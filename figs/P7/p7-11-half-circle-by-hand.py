"""P7, Chapter 11, fig:imp-half-circle-by-hand. Five points from a table."""

import math

from _p7 import page
from _p7_11 import GREY, LIQUID, STEP, STRUT, computed, impedance, plane, say, top

from chb.figlib import FULL, figure

XS = (0.1, 1 / 3, 1.0, 3.0, 10.0)
ROWS = [(x * top(), impedance(x * top())) for x in XS]
MIDDLE = LIQUID + STEP / 2
assert [(round(nu), round(z.real, 2), round(-z.imag, 2)) for nu, z in ROWS] == [(31, 30.45, 2.54), (103, 28.13, 7.71), (310, 17.85, 12.85), (929, 7.57, 7.71),
                                                                               (3096, 5.25, 2.54)]
assert all(abs(math.hypot(z.real - MIDDLE, z.imag) - 12.85) < 1e-9 for _, z in ROWS)


@figure("p7-11-half-circle-by-hand", size=(FULL, 2.05), kind="map",
        alt="Left: a table with five frequencies from 31 to 3096 hertz and the two parts of the impedance. Right: the five points in a graph with equal scales, each joined by a thin line of the same length "
            "to the middle of the base at 17.85. A half circle goes through all five.")
def hand(c):
    page(c, FULL, 2.05)
    xs, y0 = (0.8, 2.3, 3.8), 4.35
    for x, w in zip(xs, (r"$\nu$, Hz", "$Z'$", "$-Z''$"), strict=True):
        c.text((x, y0), STRUT + w)
    c.segment((0.2, y0 - 0.32), (4.4, y0 - 0.32), width=0.8)
    for k, (nu, z) in enumerate(ROWS):
        for x, w in zip(xs, (f"{nu:.0f}", f"{z.real:.2f}", f"{-z.imag:.2f}"), strict=True):
            c.text((x, y0 - 0.7 - 0.56 * k), STRUT + w)
    c.text((2.3, 0.75), STRUT + "ohm cm²", color=GREY)
    f = plane(c, 5.7, 1.2, 0.2, (0, 34), (0, 15), (0, 5, 10, 15, 20, 25, 30), (0, 5, 10, 15))
    c.curve([f(MIDDLE + 12.85 * math.cos(a * math.pi / 90), 12.85 * math.sin(a * math.pi / 90)) for a in range(91)], width=1.2)
    for _, z in ROWS:
        c.segment(f(MIDDLE, 0), f(z.real, -z.imag), color="muted", width=0.6, dash="dashed")
        computed(c, f, z, r=0.08)
    c.circle(f(MIDDLE, 0), 0.05, fill="ink", width=0.4)
    for (nu, z), pos in zip(ROWS, ("right", "above right", "above", "above left", "left"), strict=True):
        say(c, f(z.real, -z.imag), f"{nu:.0f}", pos=pos, gap=4)
