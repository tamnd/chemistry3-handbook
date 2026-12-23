"""S2, Chapter 11, fig:jrn-cherry-and-football. The Earth and a ball of all its water, and beside them a football and a cherry."""

from _s2 import Art, box, oval, page
from _s2_11 import SEA, SEA_EDGE, cherry, football, globe, mark

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-11-cherry-and-football", size=(FULL, 2.35), kind="drawing",
        alt="Two pairs. On the left is the Earth from space, and beside it a small blue ball with all the water of the Earth. On the right is a football, "
            "and beside it a cherry. The cherry and the blue ball are equally small beside the large balls.")
def cherry_and_football(c):
    page(c, FULL, 2.35)
    h = 2.54 * 2.35 - 0.05
    for x0, x1, fill in ((0.05, 6.6, "#2E3A5C"), (6.85, 13.4, "#EAF3E2")):
        Art(c).shape(box(x0, 0.05, x1, h, 0.3), fill, "#C9B99C", 1.0)
    r = 2.05
    y = 3.35
    globe(Art(c, (2.45, y), r))
    q = Art(c, (5.6, y), r * 0.1086)
    q.shape(oval((0, 0), 1.0, 1.0), SEA, SEA_EDGE, 1.0)
    q.stroke([(-0.5, 0.2), (-0.25, 0.55)], "#FFFFFF", 1.4)
    football(Art(c, (9.25, y), r))
    cherry(Art(c, (12.4, y), r * 0.1086))
    mark(c, (2.45, 0.6), "the Earth")
    mark(c, (5.5, 0.6), "water")
    mark(c, (9.25, 0.6), "football")
    mark(c, (12.35, 0.6), "cherry")
