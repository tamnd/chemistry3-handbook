"""T6, Chapter 4, section 5. Cold feed between two beds: the point goes down and to the left at once."""

# names
from _t6 import MADE, REMOVED, mark, page, says, words
from _t6_04 import FIRST_T, FIRST_X, chart, climb, end, limit, same

from chb.figlib import FULL, figure
# end

H = 3.45
SHARE = (250 - 100) / (FIRST_T - 100)
MIX = SHARE * FIRST_X


@figure("t6-04-cold-shot", size=(FULL, H), kind="graph",
        alt="The map of temperature and conversion. The first bed climbs from 300 degrees to 415 degrees and 0.957. Cold feed at 100 degrees and conversion zero is mixed in, and the point moves on a straight line down to 250 degrees and 0.456. From there the second bed climbs to 314 degrees and 0.986. A thin dashed line shows one bed from 195 degrees, which ends at the same point.")
def way(c):
    page(c, FULL, H)
    at = chart(c, (1.7, 1.4, 9.6, 7.5), ts=(80, 450), tt=(100, 150, 200, 250, 300, 350, 400, 450))
    limit(c, at, 80, 450, width=2.0)
    same(SHARE, 0.476, 3)
    same(MIX, 0.456, 3)
    t, x = end(250, MIX)
    same(t, 314, 0)
    same(x, 0.986, 3)
    single = SHARE * 300 + (1 - SHARE) * 100
    same(single, 195, 0)
    same(end(single)[1], x, 6)
    c.path([at(single, 0), at(250, MIX)], color=MADE, width=1.1, dash="dashed")
    climb(c, at, 300, 0, FIRST_T, FIRST_X, width=2.4)
    c.path([at(250, MIX), at(100, 0)], color=REMOVED, width=0.9, dash="dashed")
    c.arrow(at(FIRST_T, FIRST_X), at(252, MIX + 0.007), color=REMOVED, width=2.2)
    climb(c, at, 250, MIX, t, x, width=2.4)
    for p in ((300, 0), (FIRST_T, FIRST_X), (250, MIX), (t, x), (100, 0)):
        mark(c, *at(*p), "ink")
    words(c, *at(368, 0.45), "first bed", pos="right", colour=MADE)
    words(c, *at(268, 0.78), "second bed", pos="left", colour=MADE)
    words(c, *at(240, 0.485), "mixed", pos="left", colour=REMOVED)
    words(c, *at(124, 0.036), "cold feed", pos="right", colour=REMOVED)
    words(c, 10.0, 6.4, ["ends at 314 °C", "with 0.986"], pos="right")
    words(c, 10.0, 3.6, ["The mixed point lies on", "the line between the", "two that were mixed."], pos="right", colour=REMOVED)
    says(c, 13.35, 0.4, "computed")
