"""F7, Chapter 12, fig:brk-check-left. An octahedron with one other ligand on top."""

from _f7_11 import axes
from _f7_12 import page, paint, six

from chb.figlib import WIDE, figure


@figure("f7-12-check-which-group-is-left", size=(WIDE, 2.3), kind="structure",
        alt="An octahedron with six ligands on the axes x, y and z. The ligand on top, on the axis z, has another colour than the five others.")
def one(c):
    page(c, WIDE, 2.3)
    v = (28, 18, 1.75, (5.4, 2.85))
    paint(axes(c, v, 1.42) + six(c, v, other=(0,), rim=True))
