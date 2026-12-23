"""O1, Chapter 5, fig:trn-flat-angles. The corners of four flat rings beside the angle of a carbon atom with four single bonds."""

import math

import numpy as np
from _o1_05r import COLD, DEAR, page, tint, unit, words

from chb.figlib import FULL, figure

H = 1.9


@figure("o1-05-flat-angles", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A flat triangle, square, pentagon and hexagon with the corner angles 60, 90, 108 and 120 degrees. At the lowest corner "
            "two broken lines open by 109.5 degrees. The corners are 49.5 and 19.5 and 1.5 degrees too narrow, and the last is 10.5 degrees too wide.")
def flat_angles(c):
    page(c, FULL, H)
    side = 1.35
    for k, n in enumerate((3, 4, 5, 6)):
        x = 1.75 + 3.32 * k
        r = side / (2 * math.sin(math.pi / n))
        corner = 180 - 360 / n
        low = np.array([x, 1.55])
        o = low + (0, r)
        pts = [o + r * np.array([math.sin(math.pi + 2 * math.pi * j / n), math.cos(math.pi + 2 * math.pi * j / n)]) for j in range(n)]
        half = math.radians(109.47 / 2)
        free = [unit((s * math.sin(half), math.cos(half))) for s in (-1, 1)]
        c.polygon(pts, fill=tint(COLD, 0.88), color="ink", width=1.3)
        for d in free:
            c.segment(low, low + 1.45 * d, color=DEAR, width=1.1, dash="dashed")
        assert round(corner) == (60, 90, 108, 120)[k]
        words(c, x, 1.0, rf"$\mathbf{{{corner:.0f}^\circ}}$")
        gap = corner - 109.5
        words(c, x, 0.42, rf"${abs(gap):.1f}^\circ$ too {'narrow' if gap < 0 else 'wide'}")
