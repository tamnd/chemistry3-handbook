"""O1, Chapter 8, fig:sub-flat. The flat cation from three sides, the still picture of interactive/flat-cation-turn."""

import math

import numpy as np
from _o1_08 import CENTRE, IN, ball, dash, page, words

from chb.figlib import FULL, figure, models

RIB = 1.46                     # angstroms, calculated: structures/tert-butyl-cation.yaml


@figure("o1-08-flat-cation-turn", size=(FULL, 1.75), kind="drawing",
        alt="Three views of a cation with a water molecule on each side. From the edge the four carbon atoms stand on one upright line, with "
            "one H2O at the left and one at the right. Turned a little, the three CH3 groups stand apart. "
            "Seen from the face, the three CH3 groups make a star, "
            "and one H2O is in front of the middle.")
def flat_cation_turn(c):
    page(c, FULL, 1.75)
    s = 0.62
    for x, turn, tilt, t in ((2.3, 0, 0, "from the edge"), (6.75, 40, 12, "turned a little"), (11.2, 90, 0, "from the face")):
        see = lambda p, x=x, turn=turn, tilt=tilt: models.view(np.array([p], float), turn, tilt)[0] * s + [x, 2.55, 0]
        parts = []
        for a in (90, 210, 330):
            d = RIB * np.array([0, math.sin(math.radians(a)), math.cos(math.radians(a))])
            q = see(d)
            parts.append((q[2], "methyl", q[:2]))
            parts.append((q[2] / 2, "rib", (q[:2], see([0, 0, 0])[:2])))
        for k in (-1, 1):
            q = see([2.6 * k, 0, 0])
            parts.append((q[2], "water", q[:2]))
            parts.append((q[2] / 2, "path", (see([2.05 * k, 0, 0])[:2], see([0.5 * k, 0, 0])[:2])))
        parts.append((0.0, "centre", see([0, 0, 0])[:2]))
        parts.sort(key=lambda r: r[0])
        balls = [(k, p) for k, (_, kind, p) in enumerate(parts) if kind in ("methyl", "water", "centre")]
        for k, (_, kind, p) in enumerate(parts):
            free = kind in ("rib", "path") or all(j <= k or np.linalg.norm(q - p) > 0.4 for j, q in balls)
            if kind == "rib":
                far = np.linalg.norm(p[0] - p[1])
                if far > 0.6:
                    c.segment(p[1] + (p[0] - p[1]) * 0.27 / far, p[0] + (p[1] - p[0]) * 0.33 / far, color="ink", width=1.5)
            elif kind == "path":
                dash(c, *p, IN, 1.0)
            elif kind == "centre":
                ball(c, p, 0.27, CENTRE, r"$\mathrm{C}^+$" if all(j <= k or np.linalg.norm(q - p) > 0.2 for j, q in balls) else "")
            elif kind == "methyl":
                ball(c, p, 0.33, "white")
                if free:
                    c.text(tuple(p), r"$\mathrm{CH_3}$", size="scriptsize")
            else:
                ball(c, p, 0.36, IN)
                if free:
                    c.text(tuple(p), r"$\mathrm{H_2O}$", size="scriptsize", color="white")
        words(c, x, 0.45, t, "mutedtext")
