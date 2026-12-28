"""T6, Chapter 4, section 3. The line of the bed meets the curve of equilibrium: the end of one bed."""

# names
from _t6 import GREY, MADE, mark, page, says, words
from _t6_04 import FIRST_T, FIRST_X, chart, climb, limit

from chb.figlib import FULL, figure
# end

H = 3.45


@figure("t6-04-line-meets-curve", size=(FULL, H), kind="graph",
        alt="The red adiabatic line climbs from 300 degrees and conversion zero to the right. The dark curve of equilibrium falls slowly to the right. They cross at 415 degrees and conversion 0.957. Beyond the crossing the line goes on as a thin dashed line that no gas follows.")
def way(c):
    page(c, FULL, H)
    at = chart(c, (1.7, 1.4, 11.0, 7.5))
    limit(c, at, width=2.4)
    climb(c, at, 300, 0, FIRST_T, FIRST_X, width=2.6)
    c.path([at(FIRST_T, FIRST_X), at(420, 1)], color=MADE, width=1.0, dash="dashed")
    mark(c, *at(300, 0), MADE)
    mark(c, *at(FIRST_T, FIRST_X), "ink", r=0.11)
    words(c, *at(424, 0.80), ["the end:", "415 °C, 0.957"], pos="right")
    c.segment(at(424, 0.85), at(FIRST_T + 2, FIRST_X - 0.025), color=GREY, width=0.8)
    words(c, *at(205, 0.90), "equilibrium", pos="right")
    words(c, *at(357, 0.40), "bed without cooling", pos="right", colour=MADE)
    says(c, 13.35, 0.4, "computed")
