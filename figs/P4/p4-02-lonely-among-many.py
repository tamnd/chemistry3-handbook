"""P4, Chapter 2, fig:fad-lonely-among-many. Four A among forty B, and four P among thirty-six B."""

import random

from _p4_02 import FORMED, FULL, GREY, USED, page, tint

from chb.figlib import figure

R = 0.155


def box(c, x, kinds, seed):
    w, y0, y1 = 5.55, 0.75, 4.55
    c.rounded_rect(x, y0, x + w, y1, 0.1, color="muted", width=0.6)
    rnd, cells = random.Random(seed), [(i, j) for i in range(11) for j in range(7)]
    rnd.shuffle(cells)
    for (i, j), kind in zip(cells, kinds, strict=False):
        p = (x + 0.29 + 0.4965 * i + rnd.uniform(-0.05, 0.05), y0 + 0.31 + 0.53 * j + rnd.uniform(-0.07, 0.07))
        if kind == "A":
            c.circle(p, R, n=32, color=USED, width=1.0, fill=USED)
        elif kind == "B":
            c.circle(p, R, n=32, color=GREY, width=0.8, fill=tint(GREY, 0.7))
        else:
            c.circle((p[0] - 0.12, p[1]), R, n=32, color=FORMED, width=1.0, fill=FORMED)
            c.circle((p[0] + 0.12, p[1]), R, n=32, color=FORMED, width=1.0, fill=tint(FORMED, 0.6))


@figure("p4-02-lonely-among-many", size=(FULL, 1.95), kind="particles",
        alt="Two boxes. In the left one lie four blue balls among forty grey ones. In the right one the blue balls are gone, there are four "
            "orange pairs, and thirty-six grey balls are left.")
def lonely(c):
    page(c, FULL, 1.95)
    box(c, 0.15, ["A"] * 4 + ["B"] * 40, 12)
    box(c, 7.75, ["P"] * 4 + ["B"] * 36, 21)
    c.arrow((5.95, 2.65), (7.5, 2.65), color="muted", width=1.2)
    c.text((2.92, 0.3), "4 A and 40 B", pos="center")
    c.text((10.52, 0.3), "4 P and 36 B", pos="center")
