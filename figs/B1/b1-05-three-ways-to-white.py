"""B1, Chapter 5, fig:fld-three-ways. What heat, acid and kitchen salt do to the same small protein."""

import math

import numpy as np
from _b1 import PLUS, STRUT, badge, page
from _b1_05 import HOT, SMALL, ball, beads, opened
from chb.figlib import FULL, figure


@figure("b1-05-three-ways-to-white", size=(FULL, 3.3), kind="drawing",
        alt="Three columns. Heat: the folded ball of beads becomes a loose chain. Acid: the four beads with a minus have become grey beads without a charge, the plus beads push each other, and "
            "the chain opens. Salt: the ball stays folded, with small minus ions near its plus beads and small plus ions near its minus beads.")
def draw(c):
    page(c, FULL, 3.3)
    xs, top, low = (2.25, 6.75, 11.2), 6.0, 2.35
    for x, word, colour in zip(xs, ("heat", "acid", "salt"), (HOT, "#9333EA", "#334155")):
        ball(c, x, top, 0.5, r=0.185)
        c.arrow((x, 4.72), (x, 4.0), color=colour, width=1.8)
        c.text((x + 0.12, 4.38), STRUT + word, pos="right", color=colour, gap=3)
    # heat: a loose chain
    beads(c, opened(xs[0], 1.75, 0.43, turn=8), r=0.185)
    # acid: the minus beads take a proton, the chain is loose, and the plus beads push
    kinds = tuple("none" if k == "minus" else k for k in SMALL)
    assert kinds.count("plus") == 3 and SMALL.count("minus") == 4
    p = beads(c, opened(xs[1], 1.75, 0.43, turn=-8), kinds, r=0.185)
    q = [p[k] for k, w in enumerate(kinds) if w == "plus"]
    for a, b in ((q[0], q[1]), (q[1], q[0]), (q[1], q[2]), (q[2], q[1])):
        u = (a - b) / np.linalg.norm(a - b)
        s = 0.27 if a is not q[1] else 0.27
        c.arrow(a + 0.27 * u, a + 0.69 * u, color=PLUS, width=1.4)
    # salt: ions round the charges, and the ball stays
    at = ball(c, xs[2], low, 0.5, r=0.185)
    for k, w in enumerate(SMALL):
        if w in ("plus", "minus"):
            u = (at[k] - (xs[2], low)) / np.linalg.norm(at[k] - (xs[2], low))
            badge(c, "minus" if w == "plus" else "plus", *(at[k] + 0.42 * u), 0.12)
    for a in (75, 135, 200, 262, 318, 20):
        r = 1.72
        badge(c, "plus" if a in (75, 200, 318) else "minus", xs[2] + r * math.cos(math.radians(a)), low + r * math.sin(math.radians(a)), 0.12)
    for x, words in zip(xs, ("shakes, and opens", "plus pushes plus", "stays folded")):
        c.text((x, 0.35), STRUT + words, color="mutedtext")
