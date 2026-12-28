"""T6, Chapter 4, problem. The second bed gets a gas that is 10 degrees warmer than planned."""

# names
from _t6 import MADE, mark, page, says, words
from _t6_04 import FIRST_X, SECOND_T, SECOND_X, chart, climb, end, limit, same

from chb.figlib import FULL, figure
# end

H = 3.1


@figure("t6-04-problem-a-bed-in-summer", size=(FULL, H), kind="graph",
        alt="The enlarged corner of the map from 190 to 240 degrees and from conversion 0.95 to 1. The curve of equilibrium falls slowly. A line starts at 200 degrees and 0.957, a dashed line starts at 210 degrees and 0.954. The ends on the curve have no numbers.")
def way(c):
    page(c, FULL, H)
    at = chart(c, (2.0, 1.4, 11.0, 6.5), ts=(190, 240), xs=(0.95, 1.0), tt=(190, 200, 210, 220, 230, 240), xx=(0.95, 0.96, 0.97, 0.98, 0.99, 1.0), digits=2)
    limit(c, at, 190, 240, width=2.2)
    first = end(310)
    same(first[1], 0.954, 3)
    second = end(210, first[1])
    same(second[1], 0.997, 3)
    climb(c, at, 200, FIRST_X, SECOND_T, SECOND_X, width=2.4)
    c.path([at(210, first[1]), at(*second)], color=MADE, width=1.8, dash="dashed")
    mark(c, *at(200, FIRST_X), MADE)
    mark(c, *at(210, first[1]), MADE)
    words(c, *at(198.5, 0.972), "planned", pos="left", colour=MADE)
    words(c, *at(214.5, 0.972), "in summer", pos="right", colour=MADE)
    words(c, *at(226, 0.9905), "equilibrium", pos="right")
    says(c, 13.35, 0.4, "computed")
