"""T6, Chapter 4, section 2. Three inlets of the same gas give three lines with one slope."""

# names
from _t6 import MADE, mark, page, says, words
from _t6_04 import RISE, chart, climb

from chb.figlib import FULL, figure
# end

H = 3.1


@figure("t6-04-three-feeds", size=(FULL, H), kind="graph",
        alt="Three parallel red lines in the map of temperature and conversion. They start at 250, 300 and 350 degrees. Each one goes 120 kelvin to the right until all of A has reacted.")
def way(c):
    page(c, FULL, H)
    at = chart(c, (1.7, 1.4, 11.4, 6.7), ts=(230, 490), tt=(250, 300, 350, 400, 450))
    for t, d in ((250, "solid"), (300, "solid"), (350, "solid")):
        climb(c, at, t, 0, t + RISE, 1, width=2.4 if t == 300 else 1.6)
        mark(c, *at(t, 0), MADE)
        words(c, *at(t + 66, 0.47), f"in at {t}", pos="right", colour=MADE)
    says(c, 13.35, 0.4, "computed")
