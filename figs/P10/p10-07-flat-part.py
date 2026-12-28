"""P10, Chapter 7, section 4. The flat part between 800 and 400 BC, and the steep piece before it."""

from _p10_07 import COUNT, GREY, chances, draw_curve, height, hill, page, plot, ranges, says, words

from chb.figlib import BACK, FULL, figure, tint

H = 3.5
FLAT, STEEP = ranges(2450, 25, -1500, 0), ranges(2600, 25, -1500, 0)
assert len(FLAT) == 4 and FLAT[0][0] == -751 and FLAT[-1][1] == -414 and STEEP == [(-808, -774, STEEP[0][2])], (FLAT, STEEP)
assert abs(height(-740)[0] - 2470) < 6 and round(height(-420)[0]) == 2417


@figure("p10-07-flat-part", size=(FULL, H), kind="graph",
        alt="The curve IntCal20 from 900 to 350 BC. It drops steeply near 800 BC and is then nearly level around 2,450 until 420 BC. A band at 2,600 gives one narrow hill of years, 808 to 774 BC. A band at 2,450 gives four pieces spread over more than three centuries.")
def draw(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 4.1, 13.0, 8.0), (-900, -350), (2150, 2800), (), (2200, 2400, 2600, 2800), "", "radiocarbon age BP", ytick=lambda v: f"{v:,}")
    low = plot(c, (1.6, 1.15, 13.0, 3.1), (-900, -350), (0, 1.05), (-900, -800, -700, -600, -500, -400), (), "year", "", tick=lambda y: f"{-y} BC")
    for a, held, colour, where in ((2600, STEEP, "#6D28D9", -655), (2450, FLAT, COUNT, -850)):
        (x0, y0), (x1, y1) = at(-900, a - 25), at(-350, a + 25)
        c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=None, width=0, fill=tint(colour, 0.82), layer=BACK)
        words(c, *at(where, a + (55 if a == 2600 else -58)), rf"{a:,} $\pm$ 25", colour=colour)
        p = chances(a, 25, -1500, 0)
        # both hills have the same area, one hundred percent; the scale is that of the sharp one
        hill(c, low, p, -900, -351, max(chances(2600, 25, -1500, 0).values()), held, colour=colour)
        c.segment(at(held[0][0], 2150), at(held[0][0], a), color=GREY, width=0.6, dash="dotted")
        c.segment(at(held[-1][1], 2150), at(held[-1][1], a), color=GREY, width=0.6, dash="dotted")
    draw_curve(c, at, -900, -351, step=2)
    words(c, 1.75, 3.45, "chance of each year", pos="right", colour="mutedtext")
    says(c, 13.35, 0.2, "computed on IntCal20")
