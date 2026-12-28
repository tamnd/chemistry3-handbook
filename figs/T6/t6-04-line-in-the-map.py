"""T6, Chapter 4, section 2. The line of a bed that keeps its heat, in the map of temperature and conversion."""

# names
from _t6 import LINE, MADE, mark, page, says, words
from _t6_04 import chart, climb

from chb.figlib import FULL, figure
# end

H = 3.2


@figure("t6-04-line-in-the-map", size=(FULL, H), kind="graph",
        alt="A map with the temperature to the right and the conversion upwards. A straight red line starts at 300 degrees and no conversion and ends at 420 degrees and conversion one. A step under the line shows: half of the conversion is 60 kelvin.")
def way(c):
    page(c, FULL, H)
    at = chart(c, (1.7, 1.4, 9.6, 7.0), ts=(280, 440), tt=(300, 340, 380, 420))
    climb(c, at, 300, 0, 420, 1, width=2.6)
    mark(c, *at(300, 0), MADE)
    c.path([at(330, 0.25), at(390, 0.25), at(390, 0.75)], color=LINE, width=1.4, dash="dashed")
    words(c, *at(360, 0.19), "60 K")
    words(c, *at(393, 0.5), "half of the A", pos="right")
    words(c, 10.0, 6.4, ["all reacted:", "120 K warmer"], pos="right", colour=MADE)
    words(c, *at(311, 0.055), "the feed, nothing reacted", pos="right")
    says(c, 13.35, 0.4, "computed")
