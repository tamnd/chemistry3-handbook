"""P8, Chapter 8: one curve of the tension with a right and a wrong caption."""

import math

from _p8_08 import CMC, EDGE, FLAT, FULL, KINK, LEFT, RIGHT, TENSION, WRONG, cross, curve, dot, figure, hook, page, plot, rect, says, tint, words

LOW, FIRST = 0.5, 4.91


def before(c):
    """Below the first measured point: a drawn curve from 72 that reaches the straight line with its slope."""
    end = LEFT[1] + LEFT[0] * math.log10(FIRST)
    fall, wide = 72 - end, math.log10(FIRST / LOW)
    return 72 - fall * (math.log10(c / LOW) / wide) ** (-LEFT[0] * wide / fall)


@figure("p8-08-error-balls-at-once", size=(FULL, 3.3), kind="graph",
        alt="The surface tension against the amount of soap, on a scale of factors. It falls from 72 to 40 millinewtons per metre at 8 "
            "millimoles per litre and then stays nearly level. The falling part has the caption: here soap does its work at the edges. "
            "The level part has a crossed caption: only here soap begins to work.")
def once(c):
    page(c, FULL, 3.3)
    at = plot(c, (1.3, 1.65, 12.8, 7.1), (LOW, 80), (30, 75), (0.5, 1, 2, 5, 10, 20, 50), (30, 40, 50, 60, 70), "soap, mmol/L", "surface tension, mN/m",
              grid=True, logx=True)
    x = at(CMC, 30)[0]
    rect(c, 1.3, 1.65, x, 7.1, None, 0, tint(RIGHT, 0.9), 0)
    rect(c, x, 1.65, 12.8, 7.1, None, 0, tint(WRONG, 0.93), 0)
    curve(c, at, before, LOW, FIRST, EDGE, 1.6, "dashed", log=True)
    curve(c, at, lambda v: LEFT[1] + LEFT[0] * math.log10(v), FIRST, KINK, EDGE, 1.6, log=True)
    curve(c, at, lambda v: FLAT[1] + FLAT[0] * math.log10(v), KINK, 76, EDGE, 1.6, log=True)
    for u, v in TENSION:
        dot(c, at(u, v), r=2.0)
    hook(c, 1.75, 3.35, 0.2)
    words(c, 2.05, 3.15, ["here soap does its work", "at the edges"], pos="right", colour=RIGHT)
    cross(c, x + 0.4, 5.85, 0.17)
    words(c, x + 0.7, 5.65, ["only here does soap", "begin to work"], pos="right", colour=WRONG)
    words(c, x + 0.15, 1.85, "the balls begin", pos="right")
    c.segment((x, 1.65), (x, 7.1), color="ink", width=1.0, dash="dashed")
    says(c, 12.9, 0.3, "measured points, the dashed piece is drawn")
