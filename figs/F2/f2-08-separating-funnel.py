"""F2, Chapter 8, fig:dis-separating-funnel. The funnel in its ring, with two layers of 100 and 60 mL."""

from _f2_08 import note
from _f2_08_funnel import OIL, WET, beaker, funnel, ring

from chb.figlib import WIDE, figure


@figure("f2-08-separating-funnel", size=(WIDE, 3.6), kind="apparatus",
        alt="A glass vessel like a pear stands on its point in an iron ring. On top is a neck with a stopper, at the bottom a tap and a long stem over an open glass. There are two layers in it, "
            "and the border between them lies in the lower half.")
def vessel(c):
    c.view(-9.0, 13.5, -10.2, 16.0)
    ring(c, 0, 5.0, -7.0, -10.0, 13.0)
    c.path([(-9.0, -10.0), (-3.6, -10.0), (-3.6, -9.5), (-9.0, -9.5)], closed=True, fill="#C9CED6", width=0.7)
    s = funnel(c, (0, 0), [(60, WET), (55, OIL)])
    c.path([(-2.5, 5.0), (-1.95, 5.0)], width=2.0)
    beaker(c, 0, -10.0, w=5.6, h=6.4)
    note(c, (4.8, 14.3), "stopper", (1.6, 14.3))
    note(c, (4.8, 10.6), "upper layer", (1.6, s.levels[1] - 0.8))
    note(c, (4.8, 7.6), "border", (s.P(2.3, 0)[0], s.levels[0]))
    note(c, (4.8, 4.6), "lower layer", (0.9, 4.0))
    note(c, (4.8, 1.4), "tap, shut", (1.7, 0.1))
    note(c, (4.8, -2.2), "stem", (0.3, -2.6))
    note(c, (-4.6, 6.6), "ring", (-4.6, 5.1), pos="above")
