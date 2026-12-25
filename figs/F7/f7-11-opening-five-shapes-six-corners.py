"""F7, Chapter 11, fig:oct-opening. The five d clouds on the table, and an octahedron with six balls and an empty middle."""

from _f7_11 import DARK, NAME, balls, d_cloud, edges, page, paint

from chb.figlib import FULL, figure

PLACES = {"xy": (1.55, 4.85), "xz": (4.15, 4.85), "yz": (6.75, 4.85), "x2": (2.85, 1.75), "z2": (5.45, 1.75)}


@figure("f7-11-opening-five-shapes-six-corners", size=(FULL, 2.6), kind="orbital",
        alt="Left: five d clouds with their names. Four are clover leaves with two plus and two minus lobes, and one has two long plus lobes and a minus ring. Right: the edges of an octahedron with six yellow balls at its corners and a question mark in the empty middle.")
def opening(c):
    page(c, FULL, 2.6)
    for name, at in PLACES.items():
        v = (24, 20, 1.0, at)
        paint(d_cloud(c, v, name, 1.12))
        c.label((at[0], at[1] - 1.42), NAME[name], pos="center", size="small")
    v = (24, 20, 2.05, (10.6, 3.35))
    paint(edges(c, v, color=DARK) + balls(c, v, r=0.14))
    c.text(v[3], "?", size="large")
