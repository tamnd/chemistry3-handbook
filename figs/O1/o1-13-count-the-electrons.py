"""O1, Chapter 13, fig:oxy-count. The oxidation number of the carbon atom with the oxygen on three rungs, bond by bond."""

import math

from _o1_13 import IN, OUT, arrow, lines, mark, page, star, tint, words

from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL

H = 2.55
RED = "#C8102E"
C3 = (180, "H_3C", 1, "ink", -0.13)
RUNGS = (("ethanol", (C3, (90, "H", 1, "ink"), (270, "H", 1, "ink"), (0, "OH", 1, RED, 0.13)), (0, -1, -1, 1)),
         ("ethanal", (C3, (50, "O", 2, RED), (-50, "H", 1, "ink")), (0, 2, -1)),
         ("ethanoic acid", (C3, (50, "O", 2, RED), (-50, "OH", 1, RED, 0.13)), (0, 2, 1)))
SUMS = [sum(v) for _, _, v in RUNGS]
assert SUMS == [-1, 1, 3]


@figure("o1-13-count-the-electrons", size=(FULL, H), aspect="auto", kind="structure",
        alt="Ethanol, ethanal and ethanoic acid, with a number at each bond of the carbon atom that has the oxygen. Ethanol: 0, minus 1, minus 1, plus 1, and the sum is minus 1. "
            "Ethanal: 0, plus 2, minus 1, and the sum is plus 1. Ethanoic acid: 0, plus 2, plus 1, and the sum is plus 3. Over each of the two arrows stands: two electrons leave.")
def count(c):
    page(c, FULL, H)
    said = lambda v: f"${v:+d}$" if v else "$0$"
    for k, (name, parts, values) in enumerate(RUNGS):
        x, y = 2.1 + 4.6 * k, 4.15
        mark(c, (x, y), "accent", 0.3, 0.75)
        star(c, (x, y), parts, bond=1.25)
        for (deg, *_), v in zip(parts, values):
            t = math.radians(deg)
            side = 0.36
            u = (0.66 * math.cos(t) - side * math.sin(t), 0.66 * math.sin(t) + side * math.cos(t))
            if deg in (90, -50, 270):
                u = (0.66 * math.cos(t) + side * abs(math.sin(t)) + (0.05 if deg == -50 else 0), 0.66 * math.sin(t) + (0.12 if deg == -50 else 0))
            if deg == 50:
                u = (0.66 * math.cos(t) - 0.34, 0.66 * math.sin(t) + 0.26)
            if deg == 180:
                u = (-0.66, 0.32)
            c.text((x + u[0], y + u[1]), said(v), color=OUT if v > 0 else IN if v < 0 else "mutedtext")
        c.rounded_rect(x - 0.62, 1.2, x + 0.62, 1.95, 0.1, fill=tint("accent", 0.85), color=None, layer=FILL)
        c.text((x, 1.57), said(sum(values)))
        words(c, x, 0.55, name)
    for x in (4.4, 9.0):
        arrow(c, (x - 1.35, 1.57), (x + 1.35, 1.57))
        words(c, x, 1.9, "2 electrons leave", "mutedtext")
    assert lines
