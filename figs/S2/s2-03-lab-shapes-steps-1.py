"""S2, Chapter 3, fig:bck-lab-shapes-steps-1. Lab, steps 1 to 4: three boxes on a tray, one cup of water for each, and the freezer."""

from _s2 import (
    INK,
    PEOPLE,
    TABLE,
    WATER,
    WATER_EDGE,
    Art,
    floor,
    ground,
    page,
    person,
    strip,
)
from _s2_03 import frame, lab_tray, pouring, small, window
from _s2_fridge import fridge
from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-03-lab-shapes-steps-1", size=(FULL, 2.7), kind="drawing",
        alt="Three pictures. One: a tray with three open plastic boxes of different shape, and a cup beside it. Two: Mai pours a cup of water into a box, and the "
            "grown-up stands beside her. Three: the grown-up carries the tray with the three boxes to the open freezer at the top of the refrigerator, and a small window shows the night.")
def lab_shapes_steps_1(c):
    page(c, FULL, 2.7)
    bs = strip(c, 3, FULL, 2.7)
    x0, y0, x1, y1 = bs[0]
    ground(c, *bs[0], floor=y0 + 3.0, wall=None, under=TABLE)
    lab_tray(Art(c, ((x0 + x1) / 2, y0 + 1.0), 1.0), None)
    small(Art(c, (x1 - 0.85, y0 + 3.0), 1.1), True)
    x0, y0, x1, y1 = bs[1]
    person(c, "grandfather", (x0 + 1.25, y0 + 0.1), 0.56, left=None, right=None, look=(1, -0.6))
    person(c, "mai", (x1 - 1.1, y0 + 0.35), 0.6, left=(-1.75, 3.35), right=None, look=(-1, -0.8))
    ground(c, *bs[1], floor=y0 + 1.75, wall=None, under=TABLE)
    lab_tray(Art(c, ((x0 + x1) / 2 - 0.1, y0 + 0.55), 0.95), "one")
    q = Art(c, (x1 - 2.1, y0 + 2.35), 0.8, turn=62)
    x, y = q.T((-0.5, 1.2))[0]
    for color, w in ((WATER_EDGE, 4.6), (WATER, 2.8)):
        Art(c).stroke([(x - 0.06, y - 0.3), (x - 0.07, y0 + 0.92)], color, w)
    pouring(q)
    Art(c).dot((x1 - 2.0, y0 + 2.6), 0.18, PEOPLE["mai"]["skin"], INK, 1.0)
    x0, y0, x1, _ = bs[2]
    floor(c, bs[2], 0.7)
    fridge(Art(c, (x1 - 1.25, y0 + 0.35), 0.82), freezer="open")
    person(c, "grandfather", (x0 + 1.05, y0 + 0.2), 0.62, left=None, right=(1.55, 3.6), look=(1, 0))
    lab_tray(Art(c, (x0 + 2.0, y0 + 3.1), 0.42), "all")
    window(Art(c, (x1 - 1.25, y1 - 0.55), 0.6), "night")
    frame(c, bs)
