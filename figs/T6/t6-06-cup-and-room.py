"""T6, Chapter 6, fig:rwy-cup-and-room. Two cubes with their heat and their surface: 10 cm and 1 m."""

from _t6 import MADE, REMOVED, page, says, words
from _t6_06 import cube, same, wavy

from chb.figlib import FULL, figure


@figure("t6-06-cup-and-room", size=(FULL, 3.0), kind="drawing",
        alt="A small cube with an edge of 10 centimetres beside a cube with an edge of 1 metre, not to scale. The small one makes 1 "
            "heat and has a wall of 1. The large one makes 1000 times the heat and has 100 times the wall. For each litre the large "
            "one has a tenth of the wall.")
def views(c):
    page(c, FULL, 3.0)
    cube(c, 1.2, 2.6, 0.7, MADE)
    cube(c, 3.6, 1.6, 2.8, MADE)
    words(c, 1.6, 2.15, "edge 10 cm")
    words(c, 5.0, 1.15, "edge 1 m")
    words(c, 9.8, 6.9, ["The large one", "against the small one:"], colour="mutedtext")
    for y, a, b, ink in ((5.6, "edge", "10 times", "ink"), (4.85, "wall", "100 times", REMOVED), (4.1, "heat made", "1000 times", MADE), (2.95, "wall for each litre", "a tenth", REMOVED)):
        words(c, 10.6, y, a, pos="left", colour=ink)
        words(c, 10.9, y, b, pos="right", colour=ink)
    c.segment((7.7, 3.55), (13.0, 3.55), color="mutedtext", width=0.8)
    for y in (3.0, 4.0):
        wavy(c, (3.5, y), (2.7, y), width=1.8)
    same(6 * 1 / 1, 6, 0)
    same(6 * 0.01 / 0.001, 60, 6)
    says(c, 13.2, 0.35, "counted, the drawing is not to scale")
