"""S14, Chapter 10, fig:ice-sugar-in-water. A molecule of sucrose, flat on the page, with its eight OH groups."""

import math

import numpy as np
from _s14 import MARK, page
from _s14_06 import letter, mol
from _s14_10 import dots, step, water

from chb.figlib import FULL, figure, tint

M = mol("sucrose")
XY = [np.array([1.32 * x, 1.32 * y]) + (6.95, 3.8) for x, y in M.xy]
BONDS = [(b.a, b.b) for b in M.bonds]
S = [a.symbol for a in M.atoms]
NEXT = {i: [b if a == i else a for a, b in BONDS if i in (a, b)] for i in range(len(S))}
OH = [i for i, s in enumerate(S) if s == "O" and len(NEXT[i]) == 1]
assert len(OH) == 8 and S.count("O") == 11 and S.count("C") == 12 and len(S) == 23


@figure("s14-10-sugar-in-water", size=(FULL, 3.55), kind="drawing",
        alt="A flat drawing of a molecule of sugar: a ring of six and a ring of five, joined by an O. Eight OH groups with a teal ground stand around it. Four molecules of water are "
            "near it, joined by dotted lines, some of which start at an H of the sugar and some at an H of the water.")
def sugar(c):
    page(c, FULL, 3.55)
    for a, b in BONDS:
        p, q = XY[a], XY[b]
        u = (q - p) / np.linalg.norm(q - p)
        c.segment(p + 0.22 * u, q - 0.22 * u, width=1.2)
    ends = {}
    for i, s in enumerate(S):
        if i in OH:
            u = XY[i] - XY[NEXT[i][0]]
            left = u[0] < -0.2 if abs(u[0]) > 0.3 else False
            h = XY[i] + ((-0.33, 0) if left else (0.33, 0))
            m = (XY[i] + h) / 2
            c.rounded_rect(m[0] - 0.4, m[1] - 0.23, m[0] + 0.4, m[1] + 0.23, 0.2, fill=tint(MARK, 0.75), color=MARK, width=0.9)
            letter(c, h, "H", "small")
            ends[i] = (h, -1 if left else 1)
        letter(c, XY[i], s, "small")
    # some molecules of water: at an H of the sugar (its O waits), or at an O of the sugar (one H points there)
    done = 0
    for i, kind in ((14, "gives"), (20, "gives"), (12, "takes"), (0, "takes")):
        h, s = ends[i]
        if kind == "gives":
            o = (h[0] + s * 1.3, h[1])
            water(c, o, 0 if s > 0 else 180, r=0.25, long=0.52, width=2.2, h=0.7)
            dots(c, (h[0] + s * 0.24, h[1]), o, 0, 0.25, r=0.045, gap=0.15)
        else:
            way, turn = (180, 52.25) if i == 12 else (90, 270 - 52.25)
            o = step(XY[i], way, 1.85)
            g = min(water(c, o, turn, r=0.25, long=0.52, width=2.2, h=0.7), key=lambda p: math.dist(p, XY[i]))
            dots(c, g, XY[i], 0.18, 0.25, r=0.045, gap=0.15)
        done += 1
    assert done == 4
    c.text((0.3, 8.6), "8 OH groups", pos="right", gap=0, size="small", color=MARK)
    c.text((0.3, 0.4), "The H on the carbon atoms are left out.", pos="right", gap=0, size="footnotesize", color="mutedtext")
