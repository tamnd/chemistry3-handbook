"""S14, Chapter 7, fig:rng-summary. Four witnesses for one ring."""

import math

from _s14 import MARK, page
from _s14_07 import CC, FORM, ring

from chb.figlib import FULL, figure, tint

HEADS = (("count", "six equal places"), ("crystal", "a flat ring"), ("ruler", "139.7 pm, six times"), ("circle", "shared by all six"))


@figure("s14-07-summary-ring", size=(FULL, 1.85), kind="structure",
        alt="Four boxes in a row. Count: three small rings with two marks each, and the words six equal places. Crystal: the ring from the side, a flat line of "
            "atoms, and the words a flat ring. Ruler: a ring with a scale under one side, and the words 139.7 pm, six times. Circle: a ring with a "
            "circle, and the words shared by all six.")
def witnesses(c):
    page(c, FULL, 1.85)
    for k, (head, words) in enumerate(HEADS):
        x, y = 1.72 + 3.34 * k, 2.3
        c.rounded_rect(x - 1.58, 0.1, x + 1.58, 4.6, 0.14, color=MARK, width=1.2, fill=tint(MARK, 0.96))
        c.text((x, 4.15), head, color=MARK)
        c.text((x, 0.55), words, size="footnotesize")
        if k == 0:
            for (dx, dy), place, form in (((-0.72, 0.62), 2, "ortho"), ((0.72, 0.62), 3, "meta"), ((0, -0.62), 4, "para")):
                ring(c, (x + dx, y + dy), 0.48, marks={1: "dark", place: "dark"}, size=0.11, colour=FORM[form])
        elif k == 1:
            c.segment((x - 1.3, y), (x + 1.3, y), color="muted", width=0.8, dash="dashed")
            for a in sorted(math.radians(12 + 60 * n) for n in range(6)):
                c.circle((x + 1.05 * math.sin(a), y), 0.15, n=36, fill="#43474D", color="white", width=0.8)
        elif k == 2:
            p = ring(c, (x, y + 0.25), 0.95)
            for a, b in zip(p, p[1:] + p[:1], strict=True):
                c.equal_marks(a, b, 1, color=MARK)
            assert CC["C6H6"] == 139.7
        else:
            ring(c, (x, y), 1.05, circle=True)
