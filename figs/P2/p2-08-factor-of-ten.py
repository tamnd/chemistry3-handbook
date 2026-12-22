"""P2, Chapter 8, fig:pro-factor-of-ten. One step of pH is a factor of ten in the oxonium ions."""

import random

from _p2_08 import ACID

from chb.figlib import FULL, figure

N_A = 6.02214076e23
EDGE = (1 / (N_A * 1e-5 * 1000)) ** (1 / 3)            # m: the cube that holds one ion at pH 5
assert round(EDGE * 1e9) == 55
SIDE = 3.0


def places(n, seed):
    """n places in a square, no two on top of each other."""
    rng, out = random.Random(seed), []
    gap = min(0.5, 0.62 * SIDE / n ** 0.5)
    while len(out) < n:
        p = (rng.uniform(0.08, SIDE - 0.08), rng.uniform(0.08, SIDE - 0.08))
        if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > gap * gap for q in out):
            out.append(p)
    return out


@figure("p2-08-factor-of-ten", size=(FULL, 1.85), kind="particles",
        alt="Four boxes of the same size with dots, one dot for each oxonium ion: 1 dot at pH 5, 10 dots at pH 4, "
            "100 dots at pH 3 and 1000 dots at pH 2. The last box is nearly full.")
def factor_of_ten(c):
    for k, n in enumerate((1, 10, 100, 1000)):
        x = k * 3.45
        c.path([(x, 0), (x + SIDE, 0), (x + SIDE, SIDE), (x, SIDE)], closed=True, width=0.9, fill="#F4F6F8")
        r = (0.07, 0.07, 0.06, 0.032)[k]
        for px, py in places(n, 8 + k):
            c.circle((x + px, py), r, n=14, fill=ACID, color=None)
        c.label((x + SIDE / 2, SIDE), f"\\mathrm{{pH}}\\;{5 - k}", pos="above")
        c.text((x + SIDE / 2, 0), f"{n:,}" + (" ion" if n == 1 else " ions"), pos="below", tick=True)
    c.view(-0.1, 13.45, -0.6, 3.6)
