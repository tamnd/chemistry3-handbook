"""B3, Chapter 13, fig:sqc-dots. A corner of a plate with 46 dots in four rounds, with a fixed seed. One dot is marked in all four. Invented."""

import math
import random

from _b3 import note
from _b3_01 import words
from _b3_12 import page
from _b3_strand import FILL
from chb.figlib import FULL, figure

LIGHT = {**FILL, "A": "#22A35A"}
SIDE, TEXT = 3.1, "GATC"


def dots(n, seed=8):
    rng, out = random.Random(seed), [(1.75, 1.35)]
    while len(out) < n:
        p = (rng.uniform(0.2, SIDE - 0.2), rng.uniform(0.2, SIDE - 0.2))
        if all(math.dist(p, q) > (0.55 if q == out[0] else 0.31) for q in out):
            out.append(p)
    return [(p, TEXT if k == 0 else "".join(rng.choice("ACGT") for _ in range(4))) for k, p in enumerate(out)]


@figure("b3-13-dots-in-four-frames", size=(FULL, 2.1), aspect="auto", kind="particles",
        alt="Four dark squares side by side, for the rounds 1 to 4. Each has the same 46 dots in the same places, but the colours change from square to square. One dot has a white ring in all four squares. Its colour is yellow, green, red and blue, and under the squares stand G, A, T and C.")
def four_frames(c):
    page(c, FULL, 2.1)
    for r in range(4):
        x, y = 0.1 + 3.43 * r, 1.25
        c.polygon([(x, y), (x + SIDE, y), (x + SIDE, y + SIDE), (x, y + SIDE)], fill="#111827", color=None)
        words(c, x + SIDE / 2, y + SIDE + 0.3, f"round {r + 1}")
        for k, ((u, v), t) in enumerate(dots(46)):
            c.circle((x + u, y + v), 0.11, fill=LIGHT[t[r]], color=None)
            if k == 0:
                c.circle((x + u, y + v), 0.24, fill=None, color="white", width=1.5)
        words(c, x + SIDE / 2, 0.85, TEXT[r])
    note(c, 13.4, 0.25)
    for k, a in enumerate("ACGT"):
        c.circle((0.3 + 0.9 * k, 0.25), 0.12, fill=LIGHT[a], color=None)
        words(c, 0.52 + 0.9 * k, 0.25, a, "right")
