"""P10, Chapter 7, section 3. The whole curve IntCal20 against the line of a constant air, and a piece of 500 years."""

import math

from _p10_07 import CAL, CURVE, GREY, MEAN, TRUE_MEAN, draw_curve, height, page, plot, says, words

from chb.figlib import FULL, figure

H = 3.55


def steady(t):
    """The radiocarbon age after t years, if the air had always had the same share."""
    return t * MEAN / TRUE_MEAN


assert abs(CAL[8000][0] - 7178) < 1 and round(steady(8000), -1) == 7810 and math.isclose(steady(5700), 5568, abs_tol=1)
assert [round(height(y)[0]) for y in (-370, -330, -260)] == [2255, 2163, 2236]


@figure("p10-07-the-curve-and-the-straight-line", size=(FULL, H), kind="graph",
        alt="Above, the radiocarbon age of samples with a known year, from 50 thousand years ago to today. The curve runs below the dashed line of a constant air, by about 4 thousand years at 40 thousand and by less and less towards today. Below, the piece from 600 to 100 BC. The curve falls from about 2,510 to 2,163 in 330 BC, climbs to 2,236 in 260 BC and falls again to about 2,100.")
def draw(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 5.15, 13.0, 8.15), (50, 0), (0, 50), (50, 40, 30, 20, 10, 0), (0, 20, 40), "years before 1950, in thousands", "radiocarbon age BP, in thousands", grid=True)
    c.segment(at(50, steady(50)), at(0, 0), color=GREY, width=1.4, dash="dashed")
    c.path([at(t / 1000, CAL[t][0] / 1000) for t in sorted(CAL) if t <= 50000], color=CURVE, width=1.8)
    words(c, *at(31.5, 43), "the same air in all years", pos="right", colour="mutedtext")
    words(c, *at(38, 22), "IntCal20", colour=CURVE)
    low = plot(c, (1.6, 1.15, 13.0, 3.5), (-600, -100), (2050, 2500), (-600, -500, -400, -300, -200, -100), (2100, 2200, 2300, 2400, 2500), "year", "radiocarbon age BP", grid=True, tick=lambda y: f"{-y} BC", ytick=lambda v: f"{v:,}")
    draw_curve(c, low, -600, -100, step=2)
    c.path([low(-330, 2163), low(-330, 2110)], color=GREY, width=0.8)
    words(c, *low(-330, 2085), "330 BC")
    c.path([low(-260, 2236), low(-260, 2300)], color=GREY, width=0.8)
    words(c, *low(-260, 2330), "260 BC")
    says(c, 13.35, 0.2, "drawn from IntCal20")
