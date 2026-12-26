"""B1, Chapter 5, fig:fld-problem-charge. One residue of a small chain is changed from leucine to aspartate: inside the ball, or at the border to the water."""

import math

import numpy as np
from _b1 import MINUS, STRUT, page
from _b1_05 import SMALL, ball, bead, places
from chb.figlib import FULL, figure

INSIDE, BORDER = 13, 4                                    # beads of the small chain: its middle, and one at the border


def water(c, x, y, turn, r=0.13):
    """One molecule of water: a red ball with two white ones."""
    c.circle((x, y), r, n=24, fill="#DC2626", color="#7F1D1D", width=0.7)
    for s in (-1, 1):
        a = math.radians(turn + s * 52)
        c.circle((x + 1.05 * r * math.cos(a), y + 1.05 * r * math.sin(a)), 0.62 * r, n=20, fill="white", color="#6B7280", width=0.7)


@figure("b1-05-problem-hidden-charge", size=(FULL, 2.6), kind="drawing",
        alt="Two pictures of the same folded chain of 19 beads in water. On the left the bead in the middle, among oily beads, is now a red minus; an arrow with the letter a points to it. On the right a bead at the border is the red minus, "
            "and water molecules stand around it; an arrow with the letter b points to it.")
def draw(c):
    page(c, FULL, 2.6)
    kinds = ["oily" if k == "cys" else k for k in SMALL]
    for x, change, name in ((3.3, INSIDE, "a"), (10.1, BORDER, "b")):
        y, s = 3.15, 0.62
        at = places(x, y, s)
        ball(c, x, y, s, r=0.225, kinds=kinds, bridges=())
        bead(c, "minus", *at[change], 0.27)
        rng = np.random.default_rng(4)
        for k in range(16):
            a = 2 * math.pi * k / 16 + 0.15
            d = 1.95 + 0.42 * (k % 2)
            q = (x + d * math.cos(a), y + d * math.sin(a))
            if math.hypot(q[0] - at[BORDER][0], q[1] - at[BORDER][1]) > 0.95:
                water(c, *q, rng.uniform(0, 360))
        if change == BORDER:
            for t in (92, 142):
                a = math.radians(t)
                q = at[BORDER] + 0.52 * np.array([math.cos(a), math.sin(a)])
                water(c, *q, t + 180 - 52)
        far = (x - 2.75, 5.75) if change == INSIDE else (x + 2.75, 5.75)
        d = at[change] - far
        c.arrow(far, at[change] - 0.32 * d / np.linalg.norm(d), color=MINUS, width=1.1)
        c.text(far, STRUT + rf"\emph{{{name}}}", pos="above", color=MINUS, gap=2)
