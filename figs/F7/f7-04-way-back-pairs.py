"""F7, Chapter 4, fig:mtb-way-back. Each move of ammonia with its way back."""

from _f7 import MIRROR, SAME, TURN, around, page
from _f7_04 import SIX, TEX, back, colour

from chb.figlib import WIDE, figure


@figure("f7-04-way-back-pairs", size=(WIDE, 1.05), kind="drawing",
        alt="The six moves of ammonia in a row. E and each of the three mirrors have a round arrow that comes back to the same sign. C 3 and C 3 squared are joined by a blue arrow with two heads.")
def pairs(c):
    page(c, WIDE, 1.05)
    where = {"E": 1.0, "C3": 2.9, "C3^2": 4.9, "s1": 6.7, "s2": 8.2, "s3": 9.7}
    assert [n for n in SIX if back(n) == n] == ["E", "s1", "s2", "s3"]
    for n, x in where.items():
        c.circle((x, 0.8), 0.42, color=colour(n), width=1.1, fill="white")
        c.label((x, 0.8), TEX[n], pos="center", color=colour(n))
        if back(n) == n:
            around(c, (x, 1.55), 0.42, -50, 280, SAME if n == "E" else MIRROR, 1.1)
    c.arrow((3.4, 0.8), (4.4, 0.8), color=TURN, width=1.4, both=True)
