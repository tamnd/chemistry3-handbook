"""O3, Chapter 7, fig:ham-ring-plus. The four forms of a benzyl cation, and the acid, whose C=O carbon has no room for a plus."""

import math

import numpy as np
from _o3_07 import FILL, FULL, GREY, POOR, figure, general, page, ring, say, tint
from _o3 import bent

R3 = math.sqrt(3) / 2
UP = {1: (0, 1), 2: (-R3, 0.5), 3: (-R3, -0.5), 4: (0, -1), 5: (R3, -0.5), 6: (R3, 0.5), 7: (0, 2)}


@figure("o3-07-ring-holds-a-cation", size=(FULL, 3.0), aspect="auto", kind="structure",
        alt="Upper row: four forms of a cation with double arrows between them. The plus stands on the carbon atom beside the ring, then on an "
            "ortho atom, on the para atom and on the other ortho atom. In the first three a curved arrow shows how a pair of the ring moves. "
            "Lower row: benzoic acid. Its C=O carbon has four bonds already.")
def ring_plus(c):
    page(c, FULL, 3.0)
    forms = (("[CH2:7][C:1]1=[CH:2][CH:3]=[CH:4][CH:5]=[CH:6]1", 7, (1, 2)), ("[CH2:7]=[C:1]1[CH:2][CH:3]=[CH:4][CH:5]=[CH:6]1", 2, (3, 4)),
             ("[CH2:7]=[C:1]1[CH:2]=[CH:3][CH:4][CH:5]=[CH:6]1", 4, (5, 6)), ("[CH2:7]=[C:1]1[CH:2]=[CH:3][CH:4]=[CH:5][CH:6]1", 6, None))
    goal = {0: (1, 7), 1: (2, 3), 2: (4, 5)}
    for k, (smiles, spot, pair) in enumerate(forms):
        x = 1.7 + 3.35 * k
        d, at = general(c, smiles, x, 4.35, UP, bond=0.72, anchor=4)
        mid = np.mean([at(n) for n in range(1, 7)], axis=0)
        p = np.asarray(at(spot))
        u = (p - mid) / np.linalg.norm(p - mid)
        c.circle(tuple(p), 0.19, fill=tint(POOR, 0.65), color=None, layer=FILL)
        say(c, *(p + 0.38 * u), "$+$", POOR)
        if pair:
            a = (np.asarray(at(pair[0])) + at(pair[1])) / 2
            b = (np.asarray(at(goal[k][0])) + at(goal[k][1])) / 2
            out = np.asarray(at(goal[k][0] if goal[k][0] in pair else goal[k][1])) - mid
            side = -1 if (b - a)[0] * out[1] - (b - a)[1] * out[0] < 0 else 1
            bent(c, tuple(a), tuple(b), rise=0.36 * side)
        if k:
            c.arrow((x - 2.0, 5.1), (x - 1.35, 5.1), color="ink", width=0.8, both=True)
    c.segment((0.4, 3.0), (13.0, 3.0), color="muted", width=0.5)
    d, at = ring(c, "acid", 1.2, 1.45, bond=0.62)
    c.circle(tuple(at(7)), 0.2, fill=tint(GREY, 0.7), color=None, layer=FILL)
    say(c, 5.2, 1.7, "In the acid this carbon atom has four bonds already.", "ink", "right")
    say(c, 5.2, 1.2, "No form puts a plus of the ring here.", "mutedtext", "right")
