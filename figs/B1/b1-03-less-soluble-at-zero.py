"""B1, Chapter 3, fig:ami-sticks. Twelve balls of protein at three pH values: apart, in a clump, apart."""

import math

import numpy as np
from _b1 import GROUPS, STRUT, page, tint
from _b1_03 import bar

from chb.figlib import FULL, figure

R = 0.36


def apart(rng, x0, y0, w, h):
    """Twelve places, one in each field of a grid of 3 by 4, so that no two balls touch."""
    return [(x0 + w * (i + 0.5) / 3 + rng.uniform(-0.24, 0.24), y0 + h * (j + 0.5) / 4 + rng.uniform(-0.12, 0.12)) for j in range(4) for i in range(3)]


def clump(x, y):
    """Twelve places of a dense packing."""
    d = 2 * R + 0.01
    rows = ((3, 1.5), (4, 0.5), (3, -0.5), (2, -1.5))
    return [(x + d * (i - (n - 1) / 2), y + d * 0.866 * r) for n, r in rows for i in range(n)]


@figure("b1-03-less-soluble-at-zero", size=(FULL, 2.2), kind="drawing",
        alt="Three boxes with twelve balls each. At pH 6.7 each ball has more minus than plus signs, and the balls are apart. At pH 4.6 each ball has "
            "as many plus as minus signs, and the balls lie together in one clump. At pH 2.5 each ball has more plus than minus signs, and the "
            "balls are apart again.")
def draw(c):
    page(c, FULL, 2.2)
    rng = np.random.default_rng(11)
    for k, (ph, plus) in enumerate(((6.7, 1), (4.6, 2), (2.5, 3))):
        x, y, w, h = 0.3 + 4.4 * k, 0.95, 4.05, 4.2
        bar(c, x, y, w, h, "muted", tint("#7DB7E8", 0.88), 0.7)
        spots = clump(x + w / 2, y + 1.75) if plus == 2 else apart(rng, x, y, w, h)
        assert len(spots) == 12
        for q in spots:
            c.circle(q, R, n=48, fill="#F3EFE6", color="#8A7F6A", width=0.8)
            a0 = rng.uniform(0, 2 * math.pi)
            kinds = ["plus"] * plus + ["minus"] * (4 - plus)
            rng.shuffle(kinds)
            for j, kind in enumerate(kinds):
                p = (q[0] + 0.21 * math.cos(a0 + j * math.pi / 2), q[1] + 0.21 * math.sin(a0 + j * math.pi / 2))
                c.segment((p[0] - 0.06, p[1]), (p[0] + 0.06, p[1]), color=GROUPS[kind], width=1.2)
                if kind == "plus":
                    c.segment((p[0], p[1] - 0.06), (p[0], p[1] + 0.06), color=GROUPS[kind], width=1.2)
        c.text((x + w / 2, 0.5), STRUT + f"pH {ph}")
