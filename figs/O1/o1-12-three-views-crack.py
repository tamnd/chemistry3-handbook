"""O1, Chapter 12, fig:rad-three-views. A crack in rubber in three views."""

import numpy as np
from _o1_12 import WARM, WRONG, tint

from chb.figlib import FULL, figure, molecules
from chb.figlib import chem as ch

CUTS = {(1, 0.62), (3, 0.35), (4, 0.7), (6, 0.5)}


@figure("o1-12-three-views-crack", size=(FULL, 2.55), panels=3, kind="three-views",
        alt="Three views of a crack. What you see: a brown strip with a wedge of a crack in it. What the particles do: eight long wavy "
            "chains side by side, and four of them are cut, each at another place. What the symbols say: a bond between two atoms A and "
            "B with two hooks, and below it A and B apart with one dot each.")
def three_views(see, do, symbols):
    ch.three_views(see, do, symbols, height=10.0)
    see.polygon([(0.8, 3.4), (9.2, 3.4), (9.2, 7.0), (6.0, 7.0), (5.2, 4.5), (4.6, 7.0), (0.8, 7.0)], fill=tint(WARM, 0.35), color="#8A5A12", width=0.9)
    see.path([(2.6, 7.0), (2.75, 6.1)], color="#8A5A12", width=1.2)
    see.path([(7.6, 7.0), (7.5, 6.3)], color="#8A5A12", width=1.2)
    see.text((5, 2.2), "a crack in old rubber")
    x = np.linspace(0.5, 9.5, 160)
    for k in range(8):
        y = 8.1 - 0.72 * k + 0.16 * np.sin(2.4 * x + 1.3 * k)
        cut = [p for i, p in CUTS if i == k]
        if cut:
            m = 0.5 + 9.0 * cut[0]
            for part in (x < m - 0.28, x > m + 0.28):
                do.path(list(zip(x[part], y[part])), color="#8A5A12", width=1.4)
            for s in (-1, 1):
                do.circle((m + 0.2 * s, float(np.interp(m, x, y))), 0.12, fill=WRONG, color=None)
        else:
            do.path(list(zip(x, y)), color="#8A5A12", width=1.4)
    do.text((5, 2.2), "chains that are cut")
    s = symbols
    s.label((3.6, 7.3), r"\mathrm{A}", pos="center")
    s.label((6.4, 7.3), r"\mathrm{B}", pos="center")
    s.segment((4.2, 7.3), (5.8, 7.3), color="ink", width=1.1)
    for sign in (-1, 1):
        t = np.linspace(0, 1, 24)
        p, a, b, q = (5 + 0.15 * sign, 7.55), (5 + 0.35 * sign, 8.75), (5 + 1.2 * sign, 8.95), (5 + 1.45 * sign, 8.0)
        pts = np.array([[(1 - u) ** 3 * p[i] + 3 * (1 - u) ** 2 * u * a[i] + 3 * (1 - u) * u * u * b[i] + u ** 3 * q[i] for i in (0, 1)] for u in t])
        molecules._tipped(s, pts, "accent", half=True)
    s.path([(5, 6.4), (5, 4.9)], width=0.9, arrow="->")
    s.label((2.9, 3.8), r"\mathrm{A}", pos="center")
    s.label((7.1, 3.8), r"\mathrm{B}", pos="center")
    for x0 in (3.75, 6.25):
        s.circle((x0, 3.8), 0.13, fill="ink", color=None)
    s.text((5, 2.2), "one electron each")
