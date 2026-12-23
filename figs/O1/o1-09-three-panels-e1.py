"""O1, Chapter 9, fig:eli-three-panels-e1. E1 in arrows and energy: the bond to bromine opens, and then the proton leaves."""

import math

import numpy as np
from _o1_08 import R
from _o1_09 import CENTRE, GO, IN, OUT, mark, number, page, state, step, table, way, words

from chb.figlib import FULL, figure

OPEN, TAKE = step("tertiary-bromide-opens"), step("ethanol-takes-a-proton-from-a-cation")
K = {r["celsius"]: float(r["value"]) for r in table("solvent-1948", "rates") if r["halide"] == "2-bromo-2-methylpropane" and r["water_percent"] == "0"}
HILL = R * 1e-3 * math.log(K["55"] / K["25"]) / (1 / 298.15 - 1 / 328.15)
assert round(HILL) == 103
XS = (1.6, 4.1, 6.9, 9.4, 12.0)


@figure("o1-09-three-panels-e1", size=(FULL, 2.95), kind="mechanism",
        alt="Above, 2-bromo-2-methylpropane loses bromide with one curved arrow. Then ethanol takes a proton from a methyl group of the cation with a second "
            "arrow, and a third arrow turns the pair of the C-H bond into the double bond. At the end stand 2-methylpropene and ethanol with one more proton. "
            "Below, the energy: a high hill of 103 kJ/mol, a valley with the cation, a low second hill and a deep end.")
def panels(c):
    page(c, FULL, 2.95)
    y = 5.9
    for x, k in ((1.3, 1), (6.3, 3), (10.5, 5)):
        number(c, x, 7.2, k)
    d, at = state(c, OPEN, 1, 0.3, y - 0.1, bond=0.62)
    mark(c, at(2), CENTRE, 0.26)
    mark(c, at(5), OUT, 0.3)
    way(c, 2.55, y, 1.0)
    words(c, 3.05, y - 0.35, "slow", "mutedtext")
    d, at = state(c, TAKE, 1, 4.1, y, bond=0.62)
    mark(c, at(2), CENTRE, 0.26)
    mark(c, at(7), IN, 0.28)
    mark(c, at(5), GO, 0.26)
    way(c, 8.15, y, 1.0)
    words(c, 8.65, y - 0.35, "fast", "mutedtext")
    d, at = state(c, TAKE, 2, 9.65, y, bond=0.62)
    mark(c, at(7), IN, 0.28)
    mark(c, at(5), GO, 0.26)
    low, top, valley, second, end = 0.9, 3.9, 3.0, 3.35, 0.65
    c.path([(0.42, 0.3), (0.42, 4.3)], color="ink", width=0.8, arrow="->")
    c.label((0.17, 4.15), "E", pos="center")
    pts, levels = [(0.8, low)], [low, top, valley, second, end]
    for i in range(4):
        a, b, u, v = XS[i], XS[i + 1], levels[i], levels[i + 1]
        for t in np.linspace(0, 1, 50):
            pts.append((a + (b - a) * t, u + (v - u) * (1 - math.cos(math.pi * t)) / 2))
    pts.append((12.9, end))
    c.curve(pts, color="ink")
    c.path([(1.8, low), (3.3, low)], color="muted", width=0.7, dash="dashed")
    c.segment((2.7, top), (XS[1] - 0.15, top), color="muted", width=0.6, dash="dashed")
    c.path([(2.8, low), (2.8, top)], color="muted", width=0.9, arrow="<->")
    words(c, 2.62, 2.75, "103 kJ/mol", "ink", "left")
    words(c, 6.9, 2.0, "the cation", "ink")
    for k, (x, u) in enumerate(zip(XS, levels, strict=True)):
        up = -0.4 if k in (0, 2) else 0.4
        number(c, x, u + up, k + 1)
        c.circle((x, u), 0.07, fill="ink", color=None)
