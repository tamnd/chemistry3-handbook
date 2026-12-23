"""E1, Chapter 3, fig:tee-scratch. A round soft grain takes the film along, and a sharp hard grain leaves a scratch."""

import math

from _e1 import page, tint
from _e1_03 import DENTINE, FILM, STRUT, block

from chb.figlib import FULL, figure


@figure("e1-03-scratch-and-polish", size=(FULL, 1.85), kind="drawing",
        alt="Left, a round grain under the tip of a bristle pushes a green film in front of it, and the tooth behind it is clean. Right, a grain with corners has cut a groove "
            "into the tooth behind it.")
def scratch(c):
    page(c, FULL, 1.85)
    for k, (t, below) in enumerate((("round and soft", "the film goes"), ("sharp and hard", "the tooth goes, too"))):
        x = 0.3 + 6.75 * k
        c.text((x + 3.05, 4.3), STRUT + t)
        c.text((x + 3.05, 0.25), STRUT + below)
        block(c, x, 0.6, x + 6.1, 1.6, "tooth" if k == 0 else "", DENTINE, 0.62)
        c.path([(x + 3.75, 1.6), (x + 6.1, 1.6), (x + 6.1, 1.85), (x + 4.0, 1.85), (x + 3.8, 2.25), (x + 3.55, 2.1)], closed=True, color=FILM, width=0.8, fill=tint(FILM, 0.55))
        m = (x + 3.0, 2.15 if k == 0 else 1.95)
        if k:
            c.path([(x + 0.2, 1.63), *[(x + 0.2 + 0.1 * j, 1.28 + 0.05 * math.sin(2.1 * j)) for j in range(1, 27)], (x + 2.95, 1.28), (x + 3.15, 1.63)], closed=True, color=None,
                   fill="white")
            c.path([(x + 0.2, 1.6), *[(x + 0.2 + 0.1 * j, 1.28 + 0.05 * math.sin(2.1 * j)) for j in range(1, 27)]], color=DENTINE, width=0.8)
            c.path([(m[0] + u, m[1] + v) for u, v in ((-0.5, 0.1), (-0.15, 0.55), (0.4, 0.45), (0.55, -0.05), (0.05, -0.65), (-0.2, -0.2))], closed=True, color="ink", width=0.9,
                   fill=tint("#6B7280", 0.35))
        else:
            c.circle(m, 0.55, color="#6B7280", width=0.9, fill=tint("#6B7280", 0.65))
        c.path([(m[0] - 0.95, 3.95), (m[0] - 0.55, 3.95), (m[0] - 0.12, m[1] + 0.55), (m[0] - 0.42, m[1] + 0.5)], closed=True, color="#0F6868", width=0.8, fill=tint("#0F6868", 0.7))
        c.arrow((m[0] + 0.8, 3.1), (m[0] + 2.1, 3.1), width=1.4)
        c.text((m[0] - 1.1, 3.5), STRUT + "bristle", pos="left", gap=0)
        if k == 0:
            c.text((x + 5.2, 2.25), STRUT + "film")
