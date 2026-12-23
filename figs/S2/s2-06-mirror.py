"""S2, Chapter 6, fig:dew-mirror. A mirror that is white after a bath."""

from _s2 import CM, MATERIALS, Art, box, floor, ground, page, person, spline
from _s2_06 import reach, white_mirror

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-06-mirror", size=(FULL, 2.9), kind="drawing",
        alt=("A bathroom with light tiles. A mirror over a basin is white with tiny drops. Sam stands on the floor beside the basin and "
             "draws a smile on the mirror with one finger. You see the smile and two eyes."))
def mirror(c):
    page(c, FULL, 2.9)
    b = (0.05, 0.05, CM * FULL - 0.05, CM * 2.9 - 0.05)

    a = ground(c, *b, wall="#E8F3F4")
    for y in (2.4, 3.5, 4.6, 5.7, 6.8):
        a.stroke([(0.1, y), (13.35, y)], "#C9DEE1", 0.9, soft=False)
    for x in range(1, 13):
        a.stroke([(1.06 * x, 1.3), (1.06 * x, 7.25)], "#C9DEE1", 0.9, soft=False)
    floor(c, b, 1.25, under="#CFD6DA")
    white_mirror(Art(c, (5.7, 3.25), 1.35), 3.4, 2.65)
    s = Art(c, (8.0, 0.55))
    fill, line = "#FFFFFF", MATERIALS["metal"][1]
    s.shape(spline([(-0.35, 0.1), (0.35, 0.1), (0.42, 1.3), (-0.42, 1.3)]), fill, line, 1.3)
    s.shape(spline([(-1.75, 2.1), (-1.35, 1.35), (0, 1.1), (1.35, 1.35), (1.75, 2.1), (0, 2.05)]), fill, line, 1.4)
    s.shape(box(-1.85, 2.0, 1.85, 2.25, 0.12), fill, line, 1.3)
    s.stroke([(0, 2.25), (0, 2.62), (0.1, 2.68), (0.45, 2.62)], "#8D98A5", 5.0)
    p = person(c, "sam", (4.3, 0.55), 0.82, left=(-1.05, 1.9), right=None, look=(1, 0.2))
    reach(p, "sam", 1, (6.45, 4.62), (6.95, 4.85))
