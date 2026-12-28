"""T6, Chapter 4, section 2. More steam in the gas makes the line steeper: each part of conversion warms less."""

# names
from _t6 import MADE, mark, page, says, words
from _t6_04 import RISE, chart, climb, same

from chb.figlib import FULL, figure
# end

H = 3.25


def rise(steam):
    """The rise for one part of carbon monoxide, 6 parts that take no part and this many parts of steam: 10 parts have 120 K."""
    return RISE * 10 / (7 + steam)


@figure("t6-04-inert-gas-tilts", size=(FULL, H), kind="graph",
        alt="Three lines from the same inlet at 300 degrees. With 3 parts of steam for each part of carbon monoxide the line leans most and ends at 420 degrees. With 6 parts it ends at 392 and with 12 parts at 363. More steam makes the line steeper.")
def way(c):
    page(c, FULL, H)
    at = chart(c, (1.7, 1.4, 9.7, 7.0), ts=(280, 440), tt=(300, 340, 380, 420))
    for s, r, w in ((3, 120, 2.6), (6, 92, 1.9), (12, 63, 1.5)):
        same(rise(s), r, 0)
        climb(c, at, 300, 0, 300 + rise(s), 1, width=w)
        words(c, at(300 + rise(s), 1)[0], at(300, 1)[1] + 0.28, f"{s}", colour=MADE)
    mark(c, *at(300, 0), MADE)
    words(c, 10.1, 7.28, ["parts of steam for", "one part of CO"], pos="right", colour=MADE)
    words(c, 10.1, 3.6, ["more companions,", "a steeper line,", "a smaller rise"], pos="right")
    says(c, 13.35, 0.4, "computed")
