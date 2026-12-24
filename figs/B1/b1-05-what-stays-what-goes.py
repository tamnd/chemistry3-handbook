"""B1, Chapter 5, fig:fld-what-stays. The holds in a small folded chain, and the same chain after it has opened."""

import math

import numpy as np
from _b1 import OILY, STRUT, page, tint
from _b1_05 import HOT, SMALL, SULFUR, beads, opened, places
from chb.figlib import FULL, figure


@figure("b1-05-what-stays-what-goes", size=(FULL, 2.85), kind="drawing",
        alt="Left, a chain of 19 beads folded into a ball. Oily beads lie together inside, dotted lines join polar beads side by side, two pairs of a plus and a minus "
            "lie beside each other, and an S-S bridge joins two yellow beads. An arrow with the word opens points to the right. There the chain is loose. It has all its beads "
            "and the S-S bridge, and all other holds are gone.")
def draw(c):
    page(c, FULL, 2.85)
    x, y, s = 3.35, 3.75, 0.84
    at = places(x, y, s)
    inner = np.array([at[k] for k, w in enumerate(SMALL) if w in ("oily", "cys")])
    ring = inner[np.argsort([math.atan2(p[1] - y, p[0] - x) for p in inner])]
    ring = np.array([p for p in ring if math.dist(p, (x, y)) > 0.1])
    c.path(np.vstack([ring, ring[:1]]), color=tint(OILY, 0.82), width=30, closed=True, fill=tint(OILY, 0.82))
    for i, j in ((1, 3), (4, 6), (7, 9), (16, 18)):
        c.segment(at[i], at[j], color="ink", width=1.8, dash="dotted")
    for i, j in ((0, 18), (11, 15)):
        assert {SMALL[i], SMALL[j]} == {"plus", "minus"} and math.dist(at[i], at[j]) < 1.01 * s
        c.segment(at[i], at[j], color="#7C3AED", width=2.0, dash="dashed")
    beads(c, at, r=0.23)
    c.text((x, 6.75), STRUT + "folded")

    def tag(p, q, words, pos, colour="ink"):
        c.segment(p, q, color="muted", width=0.7)
        c.text(q, STRUT + words, pos=pos, color=colour, gap=2)
    m = (at[4] + at[6]) / 2
    tag(m, (5.0, 6.05), "hydrogen bond", "right")
    m = (at[0] + at[18]) / 2
    tag(m, (0.95, 5.25), "", "above")
    c.text((0.15, 6.0), STRUT + "plus beside", pos="right", gap=0, color="#7C3AED")
    c.text((0.15, 5.58), STRUT + "minus", pos="right", gap=0, color="#7C3AED")
    tag(at[12] + (0.32, -0.32), (5.0, 1.62), "oily together", "right", OILY)
    c.arrow((5.95, 3.75), (7.3, 3.75), color=HOT, width=1.8)
    c.text((6.6, 3.95), STRUT + "opens", pos="above", color=HOT, gap=2)
    # the open chain: a loop of beads 5 to 13 that the bridge closes, and two tails
    cx = 10.35
    p = opened(cx, 3.0)
    beads(c, p, r=0.2)
    c.text((cx, 6.75), STRUT + "open")
    c.text(((p[5] + p[13]) / 2 + (0, 0.1)), STRUT + "S-S", pos="above", color=SULFUR, gap=3)
    c.text((cx, 1.35), STRUT + "still there: chain and S-S bridge", color="mutedtext")
    c.text((3.35, 0.55), STRUT + "many weak holds", color="mutedtext")
    c.text((cx, 0.55), STRUT + "gone: all the weak holds", color="mutedtext")
