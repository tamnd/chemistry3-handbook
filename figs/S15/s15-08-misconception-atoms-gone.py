"""S15, Chapter 8, fig:yld-misconception-atoms-gone. The missing 13 g, once as a hole and once with their places."""

from _s15 import GREY, open_cup, page, spoon
from _s15_06 import cross, person, says, tick
from _s15_08 import COCOA, hand

from chb.figlib import FULL, figure, tint

assert 6 + 4 + 3 == 13


@figure("s15-08-misconception-atoms-gone", size=(FULL, 2.0), kind="drawing",
        alt="Left, with a cross: a person says, 13 g are gone. Right, with a tick: 6 g on the wall of the bowl, 4 g on the spoon and 3 g on the fingers, together 13 g.")
def f(c):
    page(c, FULL, 2.0)
    c.segment((4.75, 0.3), (4.75, 4.8), color="light", width=1.0)
    person(c, 2.3, 0.6, GREY, 1.6)
    says(c, 2.3, 3.6, 3.4, 1.0, ["13 g are gone."], (2.5, 2.45))
    cross(c, 0.5, 4.55)
    tick(c, 5.2, 4.55)
    c.text((9.2, 4.55), "Where are they?", size="large")
    open_cup(c, 6.5, 1.35, 2.5, 1.35)
    for x, y, r in ((5.65, 2.2, 0.17), (6.0, 1.7, 0.14), (7.2, 2.25, 0.18), (6.95, 1.65, 0.13), (6.5, 1.52, 0.11)):
        c.circle((x, y), r, n=20, width=0.4, color=COCOA, fill=tint(COCOA, 0.3))
    spoon(c, 8.75, 1.9, 1.9, colour=COCOA)
    hand(c, 12.0, 2.5)
    for x, g, w in ((6.5, "6 g", "bowl"), (9.25, "4 g", "spoon"), (12.0, "3 g", "fingers")):
        c.text((x, 0.95), g, size="large", color=COCOA)
        c.text((x, 0.45), w)
    for x in (7.9, 10.7):
        c.label((x, 0.95), "+", pos="center", size="large")
