"""T6, Chapter 4, section 5. Line, step back, line: two beds with a cooler between them."""

# names
from _t6 import MADE, REMOVED, mark, page, says, words
from _t6_04 import FIRST_T, FIRST_X, SECOND_T, SECOND_X, chart, climb, cool, limit

from chb.figlib import FULL, figure
# end

H = 3.45


@figure("t6-04-two-beds", size=(FULL, H), kind="graph",
        alt="The map of temperature and conversion with the falling curve of equilibrium. The first red line climbs from 300 degrees to 415 degrees and 0.957. A wavy blue arrow goes back to 200 degrees at the same height. A short second red line ends at 205 degrees and 0.998.")
def way(c):
    page(c, FULL, H)
    at = chart(c, (1.7, 1.4, 9.2, 7.5), ts=(180, 500), tt=(200, 250, 300, 350, 400, 450, 500))
    limit(c, at, 180, 500, width=2.0)
    climb(c, at, 300, 0, FIRST_T, FIRST_X, width=2.6)
    cool(c, at(FIRST_T - 4, FIRST_X - 0.012), at(202, FIRST_X - 0.012), width=2.0)
    c.path([at(200, FIRST_X), at(SECOND_T, SECOND_X)], color=MADE, width=3.0)
    mark(c, *at(300, 0), MADE)
    mark(c, *at(FIRST_T, FIRST_X), "ink", r=0.09)
    mark(c, *at(SECOND_T, SECOND_X), "ink", r=0.09)
    words(c, *at(362, 0.45), "first bed", pos="right", colour=MADE)
    words(c, *at(300, 0.86), "cooler", colour=REMOVED)
    words(c, *at(186, 0.80), ["second bed:", "a short climb"], pos="right", colour=MADE)
    words(c, 9.9, 6.3, ["CO left behind", "the first bed: 4.3 %".replace("%", r"\%"), "the second: 0.2 %".replace("%", r"\%")], pos="right", line=0.5)
    says(c, 13.35, 0.4, "computed")
