"""O1, Chapter 5, fig:trn-crowd. An upright methyl group is gauche to two bonds of the ring, and an outward one to none."""

import numpy as np
from _o1_05r import CENTRE, DEAR, GAUCHE, METHYL, chair, draw_chair, page, words

from chb.figlib import FULL, figure

H = 2.1
S = 1.35
assert round(2 * GAUCHE, 1) == 7.6 and METHYL == 7.3


@figure("o1-05-one-three-crowd", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three chairs. In two copies of the first the methyl group is upright, and a thick line of four carbon atoms, methyl, two corners and "
            "the next one, is a gauche butane, once on each side: 3.8 and 3.8 kilojoules per mole. In the third the group is outward and the thick "
            "line is a stretched, anti butane: 0.")
def crowd(c):
    page(c, FULL, H)
    corners = chair()
    for x, way, path, cost in ((2.1, "up", (1, 2), rf"${GAUCHE:.1f}$"), (6.5, "up", (5, 4), rf"${GAUCHE:.1f}$"), (10.9, "down", (1, 2), "$0$")):
        o = np.array([x, 2.55])
        groups = {0: {way: "CH3"}}
        if way == "up":
            groups |= {2: {"up": "H"}, 4: {"up": "H"}}
        col = DEAR if way == "up" else CENTRE
        p = [o + S * q[0] for q in corners]
        end = p[0] + 0.85 * S * ((corners[0][1] if way == "up" else corners[0][2]) - corners[0][0])
        u = (end - p[0]) / np.linalg.norm(end - p[0])
        c.path([end - 0.27 * u, p[0], p[path[0]], p[path[1]]], color=col, width=5.0)
        draw_chair(c, o, groups, S, line=1.0)
        words(c, x, 0.45, ("gauche: " if way == "up" else "anti: ") + cost + " kJ/mol", color=col)
