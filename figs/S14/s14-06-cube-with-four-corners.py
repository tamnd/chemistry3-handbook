"""S14, Chapter 6, fig:shp-cube-with-four-corners. A cube with four dots, and the tetrahedron between them."""

from _s14 import page
from _s14_06 import cube

from chb.figlib import WIDE, figure


@figure("s14-06-cube-with-four-corners", size=(WIDE, 1.85), kind="molecule-3d",
        alt="Left, a cube as a frame of lines with dots at four of its eight corners, and no two dots share an edge. Right, the same cube "
            "with six lines between the dots, which make a tetrahedron with four equal triangles.")
def corners(c):
    page(c, WIDE, 1.85)
    for x, body in ((2.75, False), (8.05, True)):
        cube(c, 1.25, {"turn": 24.0, "tilt": 18.0, "at": (x, 2.5), "scale": 1.0}, body=body)
    c.text((2.75, 0.3), "four corners of eight", size="small")
    c.text((8.05, 0.3), "joined: a tetrahedron", size="small")
    c.arrow((5.0, 2.5), (5.8, 2.5), width=1.4)
