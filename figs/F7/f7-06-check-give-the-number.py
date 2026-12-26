"""F7, Chapter 6, fig:chr-give. For the check: six fields with plus and minus in turn, and a mirror through one corner."""

from _f7 import MIRROR, TURN, page
from _f7_06 import PLACE, around, polar, six, six_moved

from chb.figlib import WIDE, figure

MARKS = (1, -1, 1, -1, 1, -1)


@figure("f7-06-check-give-the-number", size=(WIDE, 2.2), kind="drawing",
        alt="A triangle with one corner to the right, cut into six fields that have plus and minus in turn. A broken orange line, the mirror, goes through the corner at the right and the middle of the opposite side. A bent blue arrow shows a turn by 120 degrees.")
def give(c):
    page(c, WIDE, 2.2)
    at = (5.1, 2.8)
    six(c, at, 2.2, MARKS, size="large")
    c.segment(polar(2.2, 180, at), polar(3.2, 0, at), color=MIRROR, width=1.6, dash="dashed")
    c.text((9.1, 2.8), "the mirror", color=MIRROR)
    around(c, at, 2.45, 15, 90, TURN, 1.6)
    c.text((8.0, 4.9), "the turn", color=TURN)
    assert six_moved(MARKS, "s1") == tuple(-v for v in MARKS) and six_moved(MARKS, "C3") == MARKS and PLACE
