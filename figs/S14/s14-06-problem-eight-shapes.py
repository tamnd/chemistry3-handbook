"""S14, Chapter 6, fig:shp-problem-eight-shapes. Eight grey shapes without their lone pairs."""

from _s14 import page
from _s14_06 import EIGHT, shape

from chb.figlib import FULL, figure


@figure("s14-06-problem-eight-shapes", size=(FULL, 2.95), kind="molecule-3d",
        alt="Eight grey models, A to H. A: four balls in the directions of a tetrahedron. B: two balls on one line. C: three balls below the "
            "middle. D: six balls, up, down and four around. E: two balls with a wide angle. F: three balls in one plane. G: five balls, up, down and three "
            "around. H: two balls with a smaller angle.")
def eight(c):
    page(c, FULL, 2.95)
    for k, (n, lone, _, _, way, turn, tilt, up) in enumerate(EIGHT):
        x, y = 1.75 + 3.35 * (k % 4), 5.45 - 3.7 * (k // 4)
        shape(c, n, lone, places=way, turn=turn, tilt=tilt, scale=0.8, at=(x, y + up), hide=True, grey=True, bond=1.35)
        c.text((x - 1.45, y + 1.5), rf"\textbf{{{'ABCDEFGH'[k]}}}")
