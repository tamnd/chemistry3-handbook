"""O3, Chapter 13: check memory."""

import math

from _o3_13 import INK, OUT, number, page, words
from chb.figlib import FULL, figure, tint


@figure("o3-13-check-memory", size=(FULL, 1.6), aspect="auto", kind="drawing",
        alt="Three chains of six atoms, each with a star at its left end. Below them stand the times 0.2 ps, 3 ps and 1 ns.")
def check_memory(c):
    page(c, FULL, 1.6)
    for k, t in enumerate(("0.2 ps", "3 ps", "1 ns")):
        x = 0.75 + 4.5 * k
        pts = [(x + 0.6 * i, 2.2 + 0.3 * (i % 2)) for i in range(6)]
        c.path(pts, color=INK, width=2.0)
        for p in pts:
            c.circle(p, 0.2, fill=tint(INK, 0.6), color=INK, width=0.9, layer=3)
        sx, sy = pts[0][0] - 0.1, pts[0][1] + 0.65
        c.path([(sx + (0.28 if i % 2 == 0 else 0.12) * math.sin(math.pi * i / 5), sy + (0.28 if i % 2 == 0 else 0.12) * math.cos(math.pi * i / 5)) for i in range(10)],
               closed=True, color=OUT, fill="#FACC15", width=0.8)
        number(c, x + 3.0, 3.3, str(k + 1), r=0.22)
        words(c, x + 1.5, 1.3, "reacts after about")
        words(c, x + 1.5, 0.8, t)
