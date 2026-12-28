"""P10, Chapter 7, section 3. One radiocarbon age on the curve, and the chance of each year."""

import math

from _p10_07 import COUNT, CURVE, GREY, bell, chances, draw_curve, hill, page, plot, ranges, says, words

from chb.figlib import BACK, FILL, FULL, figure, tint

H = 3.55
AGE, U = 2250, 25
HELD = ranges(AGE, U, -900, -1)
assert [(a, b) for a, b, _ in HELD] == [(-389, -350), (-311, -207)] and [round(w) for *_, w in HELD] == [31, 64], HELD


@figure("p10-07-one-count-two-dates", size=(FULL, H), kind="graph",
        alt="The curve IntCal20 from 500 to 100 BC with a level blue band at 2,250 plus or minus 25. On the left a bell stands on its side at this height. The band meets the falling curve near 370 BC and its next crest near 260 BC. Below, the chance of each year has two hills, 389 to 350 BC with 31 percent and 311 to 207 BC with 64 percent.")
def draw(c):
    page(c, FULL, H)
    at = plot(c, (3.5, 3.6, 13.0, 8.1), (-500, -100), (2050, 2450), (), (2100, 2200, 2300, 2400), "", "radiocarbon age BP", ytick=lambda v: f"{v:,}")
    (x0, y0), (x1, y1) = at(-500, AGE - U), at(-100, AGE + U)
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=None, width=0, fill=tint(COUNT, 0.82), layer=BACK)
    c.segment(at(-500, AGE), at(-100, AGE), color=COUNT, width=1.0, dash="dashed")
    draw_curve(c, at, -500, -100, step=2)
    pts = [(2.3 - 1.75 * bell(v, AGE, U), at(-500, v)[1]) for v in range(AGE - 90, AGE + 91, 3)]
    c.path([(2.3, pts[0][1]), *pts, (2.3, pts[-1][1])], closed=True, color=COUNT, width=1.2, fill=tint(COUNT, 0.6), layer=FILL)
    words(c, 1.25, 7.0, ["the count:", rf"2,250 $\pm$ 25"], colour=COUNT)
    words(c, *at(-450, 2350), "the curve", colour=CURVE)
    low = plot(c, (3.5, 1.1, 13.0, 2.75), (-500, -100), (0, 1.05), (-500, -400, -300, -200, -100), (), "year", "", tick=lambda y: f"{-y} BC")
    p = chances(AGE, U, -900, -1)
    top = max(p.values())
    hill(c, low, p, -500, -100, top, HELD)
    for a, b, w in HELD:
        for y in (a, b):
            c.segment(low(y, p[y] / top), at(y, 2050), color=GREY, width=0.6, dash="dotted")
        words(c, low((a + b) / 2, 0)[0], 3.15, rf"{w:.0f} \%", colour=COUNT)
    words(c, 1.75, 1.9, ["the chance", "of each year"], colour="mutedtext")
    says(c, 13.35, 0.2, "our count, computed on IntCal20")


assert math.isclose(sum(chances(AGE, U, -900, -1).values()), 1)
