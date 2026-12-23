"""S14, Chapter 6, fig:shp-misconception-flat-cross. One cross, right as a list of pairs and wrong as a shape."""

from _s14 import page
from _s14_06 import SHARED, band, cross, on_paper, shape, strike, tick

from chb.figlib import FULL, figure


@figure("s14-06-misconception-flat-cross", size=(FULL, 1.75), kind="molecule-3d",
        alt="Three drawings of methane. Left, the cross with a pale band on each line and a tick: four shared pairs. Middle, the same cross "
            "with an angle of 90 degrees, struck out. Right, a model with the true angle, 109.5 degrees, and a tick.")
def flat_cross(c):
    page(c, FULL, 1.75)
    y = 2.6
    for u in ((0, 1), (1, 0), (0, -1), (-1, 0)):
        band(c, (2.3 + 0.35 * u[0], y + 0.35 * u[1]), (2.3 + 0.75 * u[0], y + 0.75 * u[1]), r=0.17)
    cross(c, (2.3, y), "HHHH", bond=1.1, colour=SHARED)
    c.text((2.3, 0.72), "as a list: 4 shared pairs", size="small")
    tick(c, 2.3, 0.28)
    cross(c, (6.75, y), "HHHH", bond=1.1)
    c.arc((6.75, y), 0.5, 0, 90, color="#BE123C", width=1.4)
    c.label((7.12, y + 0.36), r"90^\circ", pos="above right", gap=1, color="#BE123C")
    c.text((6.75, 0.72), "as a shape: 90° between bonds", size="small")
    strike(c, 6.75, 0.28, 0.14)
    shape(c, 4, places=on_paper(20), turn=0, tilt=0, centre="C", ends="H", scale=0.95, bond=1.4, at=(11.2, y - 0.1), marks=[(1, 2, r"109.5^\circ", 0.75)])
    c.text((11.2, 0.72), "the shape: 109.5°", size="small")
    tick(c, 11.2, 0.28)
    for x in (4.45, 8.95):
        c.segment((x, 0.2), (x, 4.2), color="light", width=0.8)
