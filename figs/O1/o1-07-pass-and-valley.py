"""O1, Chapter 7, fig:hil-pass-and-valley. A walker on a pass and a tent in a high valley, each with a small push."""

from _o1_07 import HILL, WARM, ground, page, smooth, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("o1-07-pass-and-valley", size=(FULL, 2.4), kind="drawing",
        alt="Mountains with a walker on a pass at the left and a tent in a high valley at the right. From the walker arrows lead down on both sides. Beside the tent "
            "arrows lead back to the bottom of the valley.")
def walk(c):
    page(c, FULL, 2.4)
    pts = smooth([(0.2, 1.0), (4.0, 3.6), (8.9, 2.2), (12.2, 4.3), (13.3, 3.7)], 60)
    ground(c, pts, 0.3, HILL, 0.86)
    c.path(pts, color=HILL, width=1.4)
    ph.person(c, (4.0, 3.62), h=1.25, arm=-50)

    def beside(a, b, up=0.3):
        """An arrow along the ground from the place a to the place b."""
        at = [(x, y + up) for x, y in pts if min(a, b) <= x <= max(a, b)]
        return at if a < b else at[::-1]

    for a, b in ((3.55, 2.1), (4.45, 6.2)):
        c.path(beside(a, b), color=WARM, width=1.4, arrow="->")
    for a, b in ((7.0, 8.2), (10.8, 9.6)):
        c.path(beside(a, b), color="#1D4ED8", width=1.4, arrow="->")
    c.polygon([(8.4, 2.24), (8.9, 3.0), (9.4, 2.24)], color="#B45309", width=1.0, fill=tint("#B45309", 0.6))
    c.path([(8.78, 2.24), (8.9, 2.75), (9.02, 2.24)], color="#B45309", width=0.8)
    c.text((4.0, 5.2), "on the pass: a push brings her down", pos="above", gap=0, color=WARM)
    c.text((8.9, 1.55), "in the valley: a push,", pos="center", color="#1D4ED8")
    c.text((8.9, 1.13), "and she comes back", pos="center", color="#1D4ED8")
