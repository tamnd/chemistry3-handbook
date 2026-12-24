"""I2, Chapter 1, fig:wer-cell. The same cell with sugar, an ordinary salt and the yellow salt."""

import math

from _i2_01 import YELLOW, page, panel, strew, tint

from chb.figlib import FULL, figure

COLOURS = "real"
# words, colour of the large piece, its sign, small ions for one formula unit, angle of the needle
CELLS = (("sugar in water", "#94A3B8", "", 0, 160), ("an ordinary salt", "#2563EB", "+", 1, 115), ("the yellow salt", YELLOW, "3+", 3, 40))
UNITS = 4


@figure("i2-01-cell-and-needle", size=(FULL, 2.5), aspect="auto", kind="particles",
        alt="Three equal cells, each with two plates in the water and a dial above. In the first are four neutral pieces of sugar, and the "
            "needle stays at the left end. In the second are four plus and four minus pieces, and the needle goes to the middle. In the third "
            "are four large pieces with charge 3 plus and twelve minus pieces, and the needle goes far to the right.")
def cell_and_needle(c):
    page(c, FULL, 2.5)
    for k, (words, hue, sign, n, turn) in enumerate(CELLS):
        x0 = 0.1 + 4.45 * k
        panel(c, x0, 0.1, x0 + 4.3, 6.25)
        o, r = (x0 + 2.15, 4.75), 1.15
        c.path([(o[0] + r * math.cos(math.radians(a)), o[1] + r * math.sin(math.radians(a))) for a in range(20, 161, 5)], width=1.2)
        for a in (160, 125, 90, 55, 20):
            u, v = math.cos(math.radians(a)), math.sin(math.radians(a))
            c.segment((o[0] + 0.88 * r * u, o[1] + 0.88 * r * v), (o[0] + r * u, o[1] + r * v), width=1.0)
        a = math.radians(turn)
        c.arrow(o, (o[0] + 0.86 * r * math.cos(a), o[1] + 0.86 * r * math.sin(a)), color="#BE123C", width=1.6)
        c.circle(o, 0.08, fill="ink", width=0.5)
        left, low, wide = x0 + 0.55, 0.85, 3.2
        c.polygon([(left, low), (left + wide, low), (left + wide, low + 2.75), (left, low + 2.75)], fill="#EFF6FF", color=None, width=0)
        c.path([(left, low + 3.0), (left, low), (left + wide, low), (left + wide, low + 3.0)], width=1.3)
        for s, px in ((-1, left + 0.2), (1, left + wide - 0.2)):
            c.segment((px, low + 0.3), (px, low + 3.1), color="#475569", width=3.2)
            c.path([(px, low + 3.1), (px, 4.6), (o[0] + 0.3 * s, 4.6), (o[0] + 0.09 * s, 4.72)], color="#475569", width=1.0)
        sizes = [0.28] * UNITS + [0.15] * UNITS * n
        at = strew(sizes, left + 0.35, low + 0.08, left + wide - 0.35, low + 2.65, seed=k + 4, gap=0.1)
        for p, size in zip(at, sizes, strict=True):
            green = size < 0.2
            c.circle(p, size, fill=tint("#15803D" if green else hue, 0.6), color="#15803D" if green else hue, width=1.0)
            if green:
                c.segment((p[0] - 0.08, p[1]), (p[0] + 0.08, p[1]), color="#14532D", width=1.2)
            elif sign:
                c.label(p, sign, pos="center", size="footnotesize", tick=True, gap=0)
        c.text((x0 + 2.15, 0.46), rf"\strut {words}", gap=0)
