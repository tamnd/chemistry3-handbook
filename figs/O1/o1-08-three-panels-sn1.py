"""O1, Chapter 8, fig:sub-three-sn1. An exchange in two steps in arrows, energy and space, with the same five moments."""

import math

import numpy as np
from _o1_08 import CENTRE, IN, OUT, R, ball, dash, mark, page, state, step, table, words

from chb.figlib import FULL, figure

OPEN, COVER = step("tertiary-chloride-opens"), step("water-and-tertiary-cation")
K = {r["celsius"]: float(r["value"]) for r in table("solvent-1948", "rates") if r["halide"] == "2-bromo-2-methylpropane" and r["water_percent"] == "20"}
HILL = R * 1e-3 * math.log(K["55"] / K["25"]) / (1 / 298.15 - 1 / 328.15)
assert round(HILL) == 97
XS = (1.55, 4.05, 6.75, 9.35, 11.9)


def number(c, x, y, k):
    c.circle((x, y), 0.24, fill="white", color="ink", width=0.8)
    c.text((x, y), str(k))


def model(c, x, y, lean, o, cl, scale=0.36):
    """The carbon atom with three CH3 groups that lean by `lean` (1/3 to the left, 0 flat). o and cl are (distance in angstroms, part of the bond)."""
    see = lambda p: np.array([x + scale * (p[0] + 0.3 * p[2]), y + scale * (p[1] - 0.16 * p[2])])
    k = np.zeros(3)
    out = math.sqrt(1 - lean ** 2)
    legs = [1.5 * np.array([-lean, out * math.cos(a), out * math.sin(a)]) for a in (0, 2 * math.pi / 3, 4 * math.pi / 3)]
    for d, part, side in ((*o, -1), (*cl, 1)):
        q = np.array([side * d, 0, 0])
        if part == 1:
            c.segment(see(k), see(q), color="ink", width=1.4)
        elif part:
            dash(c, see(k), see(q), "ink", 1.2)
    for p in sorted(legs, key=lambda p: p[2]):
        if p[2] <= 0:
            c.segment(see(k), see(p), color="ink", width=1.4)
            ball(c, see(p), 0.2, "#D1D5DB")
    ball(c, see(k), 0.22, CENTRE)
    for p in legs:
        if p[2] > 0:
            c.segment(see(k), see(p), color="ink", width=1.4)
            ball(c, see(p), 0.2, "#D1D5DB")
    ball(c, see((-o[0], 0, 0)), 0.23, IN, "$\\mathrm{O}$")
    ball(c, see((cl[0], 0, 0)), 0.27, OUT, "$\\mathrm{Cl}$")


@figure("o1-08-three-panels-sn1", size=(FULL, 3.6), kind="drawing",
        alt="Three rows with five moments side by side. Arrows: 2-chloro-2-methylpropane loses chloride with one curved arrow, the cation takes a pair of water "
            "with a second arrow, and a product with a plus sign at oxygen is there. Energy: a curve over a high first hill of 97 kJ/mol at 2, down into a "
            "valley at 3, over a small second hill at 4, and down to 5. Space: in 1 the three grey methyl groups lean to the left, in 3 they stand "
            "in one plane with no partner bound, and in 5 they lean to the right with oxygen bound on the left.")
def three_panels(c):
    page(c, FULL, 3.6)
    y1, y3 = 7.75, 0.85
    for x, k in ((1.35, 1), (6.1, 3), (11.55, 5)):
        number(c, x, 8.85, k)
    for k, x in enumerate(XS):
        number(c, x, 2.1, k + 1)
        if k:
            c.segment(((XS[k - 1] + x) / 2, 0.1), ((XS[k - 1] + x) / 2, 2.35), color="light", width=0.7)
    # row 1
    d, at = state(c, OPEN, 1, 0.35, y1 - 0.1)
    mark(c, at(2), CENTRE, 0.26)
    mark(c, at(5), OUT, 0.32)
    d, at = state(c, COVER, 1, 4.55, y1 - 0.1)
    mark(c, at(2), CENTRE, 0.26)
    mark(c, at(7), IN, 0.32)
    d, at = state(c, COVER, 2, 10.6, y1 - 0.1)
    mark(c, at(2), CENTRE, 0.26)
    mark(c, at(7), IN, 0.32)
    # row 2
    low, top, valley, second, end = 3.25, 6.2, 5.35, 5.72, 3.05
    c.path([(0.42, 2.7), (0.42, 6.5)], color="ink", width=0.8, arrow="->")
    c.label((0.17, 6.35), "E", pos="center")
    pts, levels = [(0.8, low)], [low, top, valley, second, end]
    for i in range(4):
        a, b, u, v = XS[i], XS[i + 1], levels[i], levels[i + 1]
        for t in np.linspace(0, 1, 50):
            pts.append((a + (b - a) * t, u + (v - u) * (1 - math.cos(math.pi * t)) / 2))
    pts.append((12.8, end))
    c.curve(pts, color="ink")
    c.path([(1.75, low), (3.25, low)], color="muted", width=0.7, dash="dashed")
    c.segment((2.65, top), (XS[1] - 0.15, top), color="muted", width=0.6, dash="dashed")
    c.path([(2.75, low), (2.75, top)], color="muted", width=0.9, arrow="<->")
    words(c, 2.6, 5.1, "97 kJ/mol", "ink", "left")
    for k, (x, y) in enumerate(zip(XS, levels, strict=True)):
        up = -0.4 if k == 2 else 0.4
        number(c, x, y + up, k + 1)
        c.circle((x, y), 0.07, fill="ink", color=None)
    # row 3
    for x, lean, o, cl in zip(XS, (1 / 3, 0.18, 0, -0.12, -1 / 3), ((3.2, 0), (2.9, 0), (2.7, 0), (2.2, 0.5), (1.5, 1)),
                              ((1.8, 1), (2.4, 0.5), (2.7, 0), (2.9, 0), (3.2, 0)), strict=True):
        model(c, x + 0.18 * (o[0] - cl[0]), y3, lean, o, cl)
