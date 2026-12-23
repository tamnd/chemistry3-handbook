"""A1, Chapter 6, fig:act-cloud. The mean crowd round one plus ion as shades, and as two curves."""

import math

from _a1_06 import MINUS, PLUS, STRUT, W, chance, ion, page, thickness, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("a1-06-cloud-round-one-ion", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Left: a plus ion in shades of blue that get paler with the distance, with a dashed ring at 0.96 nm. Right: the number of ions against chance, from 0.3 to 4 nm. "
            "The curve for minus ions falls from above 3 to 1, the curve for plus ions rises to 1.")
def cloud(c):
    page(c, FULL, 2.75)
    x0, y0, k = 2.75, 3.75, 0.95
    steps = [2.6 - 0.1 * j for j in range(24)]
    for r in steps:
        more = chance(r, 0.1, -1) - chance(r, 0.1, 1)
        c.circle((x0, y0), k * r, n=90, fill=tint(MINUS, 1 - min(0.75, 0.34 * more ** 0.7)), color=None)
    c.circle((x0, y0), k * thickness(0.1), n=90, color=MINUS, width=0.9, dash="dashed")
    ion(c, x0, y0, 1, 0.24, width=1.4)
    c.segment((x0, y0 - 2.75), (x0 + k * 2, y0 - 2.75), color="ink", width=1.2)
    for x in (x0, x0 + k * 2):
        c.segment((x, y0 - 2.67), (x, y0 - 2.83), color="ink", width=1.0)
    c.text((x0 + k, y0 - 3.15), "2 nm")
    c.text((x0, 6.6), STRUT + "the mean of very many moments")
    f = ph.Frame(c, (0, 4), (0, 3.5), box=(7.0, 1.15, W - 0.4, 6.1))
    f.axes("", "", xticks=range(5), yticks=range(4), grid=True)
    c.path([f(0, 1), f(4, 1)], color="muted", width=1.0, dash="dashed")
    for sign, ink in ((-1, MINUS), (1, PLUS)):
        c.path([f(r, chance(r, 0.1, sign)) for r in [0.31 + 0.0123 * j for j in range(301)] if chance(r, 0.1, sign) <= 3.5], color=ink, width=1.7)
        c.segment(f(0.5, 0), f(0.5, chance(0.5, 0.1, sign)), color="muted", width=0.6)
        v = chance(0.5, 0.1, sign)
        c.circle(f(0.5, v), 0.08, n=18, fill=ink, color="white", width=0.5)
        c.text(f(0.5, v), f"{v:.1f}" if sign < 0 else f"{v:.1f}", pos="right", color=ink, gap=4)
    ion(c, *f(1.55, 1.75), -1, 0.2)
    c.text(f(1.7, 1.75), STRUT + "minus ions", pos="right", color=MINUS)
    ion(c, *f(1.55, 0.55), 1, 0.2)
    c.text(f(1.7, 0.55), STRUT + "plus ions", pos="right", color=PLUS)
    c.text(f(4, 1.02), STRUT + "chance", pos="above left", color="mutedtext", gap=1)
    c.text((10.0, 0.3), STRUT + "distance from the plus ion in nm", color="mutedtext")
    c.text((7.0, 6.6), STRUT + "times as often as by chance", pos="right", gap=0)
    assert math.isclose(chance(0.5, 0.1, -1), 2.34, abs_tol=0.01) and abs(chance(2, 0.1, -1) - 1.045) < 0.003
