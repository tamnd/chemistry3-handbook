"""B1, Chapter 10, fig:swe-five-doubles. Five double sugars as plates: beta-1,6; beta-1,1-beta with the second ring turned over; lactose; sucrose; alpha-1,3."""

from _b1 import page
from _b1_10 import Plate, group, number, plates, stop, tag, wedge
from chb.figlib import FULL, figure

H, S = 2.7, 0.6


@figure("b1-10-problem-five-doubles", size=(FULL, H), kind="structure",
        alt="Five pairs of rings with the letters A to E, seen from above, with numbered corners. Full wedges come out of the paper and broken ones go behind it. A: a full wedge from carbon 1 of the left ring to an oxygen atom and on to carbon 6 of the right ring. B: carbon 1 to carbon 1; at the right ring the numbers go round against the clock, carbon 6 is on a broken wedge and so is its link. C: the left ring has its OH group at carbon 4 on a full wedge; a full wedge leads from carbon 1 to the oxygen atom and a broken one from there to carbon 4 of the right ring. D: a broken wedge from carbon 1 of a ring of six and a full wedge to carbon 2 of a ring of five. E: a broken wedge from carbon 1 and a full wedge to carbon 3 of the right ring.")
def f(c):
    page(c, FULL, H)
    top, low = 5.0, 1.45
    for x, y, letter in ((0.0, top, "A"), (4.75, top, "B"), (8.95, top, "C"), (2.1, low, "D"), (7.2, low, "E")):
        tag(c, letter, x, y + 1.6)
    a = Plate(c, 1.05, top + 0.4, turn=60, size=S)
    b = Plate(c, 3.0, top - 0.75, turn=60, size=S, show=(1,), six=False, far=0.5)
    six = b.end(5, 0.5)
    o = six - (0.45, -0.3)
    wedge(c, b[5], six, "w")
    c.segment(six, stop(six, o), color="ink", width=1.2)
    group(c, o, "O")
    wedge(c, a[1], stop(a[1], o), "w")
    number(c, six + (0.18, 0.16), 6)
    a = Plate(c, 5.4, top, turn=60, size=S)
    b = Plate(c, 7.7, top, turn=120, size=S, over=True)
    plates(c, a, 1, "up", b, 1, "up")
    a = Plate(c, 10.05, top, "gal", turn=60, size=S, show=(4,), far=0.5)
    b = Plate(c, 12.25, top, turn=60, size=S, show=(1,), far=0.5)
    plates(c, a, 1, "up", b, 4, "down")
    a = Plate(c, 2.75, low, form="a", turn=60, size=S)
    b = Plate(c, 5.05, low, "frf", turn=252, size=S)
    plates(c, a, 1, "down", b, 2, "up")
    b.arm(2, 1, "down", 108)
    a = Plate(c, 7.85, low, form="a", turn=60, size=S)
    b = Plate(c, 10.15, low, turn=0, size=S, show=(1,), far=0.5)
    plates(c, a, 1, "down", b, 3, "up")
