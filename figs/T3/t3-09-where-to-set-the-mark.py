"""T3, Chapter 9, fig:dlt-where-to-set-the-mark. One test has a mark that decides how ready it is to cry "harmful". Slide the mark
to catch more harmful ones (finds rises) and it cries wolf more often (clears falls). No single mark makes both high; the mark is a
choice about which mistake you would rather make. Invented curves of the usual shape."""

from _t3 import RIGHT, WRONG, page, says, words
from _t3_09 import Paper
from chb.figlib import figure


@figure("t3-09-where-to-set-the-mark", size=(5.3, 2.9), kind="graph", aspect="auto",
        alt="Two curves against the position of a mark, from cautious on the left to eager on the right. One curve, finds, rises "
            "from low to high: an eager test catches more harmful ones. The other, clears, falls from high to low: an eager test "
            "wrongly flags more harmless ones. They cross in the middle. No mark makes both high at once. Invented.")
def mark(c):
    page(c, 5.3, 2.9)
    p = Paper(c, (2.4, 11.4), (1.7, 6.6), (0.0, 1.0), (0.0, 1.0))
    p.bottom([0.0, 0.5, 1.0], names=["cautious", "middle", "eager"], says="where the mark is set")
    p.left([0.0, 0.5, 1.0], says="share")
    p.line(lambda m: m ** 0.6, colour=RIGHT, width=1.6)
    p.line(lambda m: (1 - m) ** 0.6, colour=WRONG, width=1.6)
    fx, fy = p.at(0.88, 0.88 ** 0.6)
    words(c, fx + 1.2, fy, "finds (catches harm)", colour=RIGHT, pos="right", size="small")
    cx, cy = p.at(0.88, (1 - 0.88) ** 0.6)
    words(c, cx + 1.2, cy, "clears (spares the clean)", colour=WRONG, pos="right", size="small")
    says(c, 11.4, 0.4, "invented curves of the usual shape")
