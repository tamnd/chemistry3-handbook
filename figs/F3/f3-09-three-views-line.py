"""F3, Chapter 9, fig:fit-three-views-line. Glasses of dye in three views: the colour, the particles, the line."""

import numpy as np
from _f3_09 import LINE, READ, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

COUNTS = [3, 6, 9, 12]
rng = np.random.default_rng(11)


def places(n, x0, x1, y0, y1, far=0.42):
    """n places in a box, none closer to another than `far`."""
    out = []
    while len(out) < n:
        p = (rng.uniform(x0, x1), rng.uniform(y0, y1))
        if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > far * far for q in out):
            out.append(p)
    assert len(out) == n
    return out


@figure("f3-09-three-views-line", size=(FULL, 2.35), panels=3, cols=3, kind="three-views",
        alt="Three pictures of the same four glasses. What you see: four glasses of dye, each darker than the one before. What the "
            "particles do: four boxes of equal size with 3, 6, 9 and 12 particles of dye. What the symbols say: four points "
            "on the line y = A + Bx.")
def three_views_line(*cs):
    see, do, says = ch.three_views(*cs)
    for k, n in enumerate(COUNTS):
        x = 0.5 + 2.4 * k
        fill = tint(READ, 0.86 - 0.24 * k)
        see.polygon([(x + 0.14, 2.4), (x + 1.66, 2.4), (x + 1.76, 6.2), (x + 0.04, 6.2)], fill=fill, color=fill, width=0.1)
        see.path([(x, 7.4), (x + 0.12, 2.3), (x + 1.68, 2.3), (x + 1.8, 7.4)], width=0.9)
        do.polygon([(x, 2.3), (x + 1.8, 2.3), (x + 1.8, 7.4), (x, 7.4)], width=0.7)
        for p in places(n, x + 0.3, x + 1.5, 2.65, 7.05):
            do.point(p, color=READ, r=1.7)
        do.label((x + 0.9, 2.2), str(n), pos="below")
    see.arrow((0.9, 1.4), (9.0, 1.4), color="muted", width=0.7)
    see.text((4.95, 1.25), "more dye", pos="below")

    def at(n):
        return 1.4 + 0.62 * n, 2.9 + 0.36 * n

    says.arrow((1.2, 2.3), (9.7, 2.3), width=0.7)
    says.arrow((1.2, 2.3), (1.2, 8.3), width=0.7)
    says.segment(at(0), at(13), color=LINE, width=1.1)
    for n in COUNTS:
        says.point(at(n), color=READ, r=2.2)
    says.label((9.5, 2.2), "x", pos="below")
    says.label((1.1, 8.0), "y", pos="left")
    says.label((6.4, 3.5), "y = A + Bx", pos="center", color=LINE)
