"""S2, Chapter 11, fig:jrn-problem-count-the-drops. Problem: twenty drops, and a leaf hides those in the river."""

from _s2 import MAIN, Art, box, page, spline
from _s2_11 import drops_at, land, mark

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-11-problem-count-the-drops", size=(FULL, 3.15), kind="drawing",
        alt="The map with a sign: 20 drops. Ten drops are in the sea. Four are in the cloud. Three stars of snow are on the hill. A large green leaf lies "
            "on the river, so nobody can see how many drops are there.")
def problem_count_the_drops(c):
    page(c, FULL, 3.15)
    land(c)
    drops_at(c, {"sea": 10, "cloud": 4, "hill": 3})
    mark(c, (2.0, 7.2), "20 drops")
    a = Art(c, (3.75, 1.35), 1.0, turn=4)
    a.shape(spline([(-0.1, 0.1), (0.9, 1.15), (2.5, 1.45), (4.2, 0.85), (5.3, 0.0), (4.1, -0.75), (2.4, -1.05), (0.8, -0.8)]), "#6FAF52", "#2F6B2E", 1.6)
    a.stroke([(-0.7, 0.05), (2.4, 0.15), (5.0, 0.0)], "#2F6B2E", 1.8)
    for x in (0.9, 1.9, 2.9, 3.8):
        a.stroke([(x, 0.12), (x + 0.65, 0.75)], "#2F6B2E", 1.2)
        a.stroke([(x, 0.12), (x + 0.6, -0.5)], "#2F6B2E", 1.2)
    c.text(a.T((2.35, 0.5))[0], r"\textbf{?}", size="Huge", color="#FFFFFF")
    c.path(box(0.05, 0.05, 13.4, 7.9, 0.3), closed=True, color="#C9B99C", width=1.0, layer=MAIN)
