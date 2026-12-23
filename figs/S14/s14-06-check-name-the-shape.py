"""S14, Chapter 6, fig:shp-check-name-the-shape. Four molecules with their lone pairs, for the reader to name."""

from _s14 import page
from _s14_06 import ANGLE, bent, pyramid, shape

from chb.figlib import FULL, domains, figure

OF2 = 103                       # degrees, rounded, for the drawing only


@figure("s14-06-check-name-the-shape", size=(FULL, 1.6), kind="molecule-3d",
        alt="Four models, A to D. A: Si with four H and no lone pair. B: O with two F and two orange drops. C: N with three F below and one "
            "orange drop on top. D: B with three F in one plane and no lone pair.")
def name_it(c):
    page(c, FULL, 1.6)
    k = {"scale": 0.9, "bond": 1.35}
    shape(c, 4, 0, places=domains.directions(4)[0], turn=35, tilt=12, at=(1.9, 1.75), centre="Si", ends="H", **k)
    shape(c, 4, 2, places=bent(OF2), turn=30, tilt=8, at=(5.2, 2.0), centre="O", ends="F", **k)
    shape(c, 4, 1, places=pyramid(ANGLE["NF3"], start=20), turn=0, tilt=14, at=(8.5, 1.9), centre="N", ends="F", **k)
    shape(c, 3, 0, turn=0, tilt=0, at=(11.75, 1.75), centre="B", ends="F", **k)
    for x, t in zip((0.4, 3.75, 7.0, 10.3), "ABCD", strict=True):
        c.text((x, 3.65), rf"\textbf{{{t}}}")
