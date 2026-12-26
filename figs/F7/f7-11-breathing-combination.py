"""F7, Chapter 11, fig:oct-breathing. Six equal signs, and the s orbital that they meet."""

from _f7_11 import balls, edges, page, paint, pattern, s_cloud, signs, sticks, tie

from chb.figlib import FULL, figure


@figure("f7-11-breathing-combination", size=(FULL, 2.3), kind="orbital",
        alt="Left: six ligands on the corners of an octahedron, each with a round plus cloud of the same size, with the name a1g. Right: a round plus cloud on the metal in the middle, with the name s, and the six ligands as small balls.")
def both(c):
    page(c, FULL, 2.3)
    v = (28, 20, 1.6, (3.6, 3.2))
    paint(edges(c, v) + sticks(c, v) + signs(c, v, pattern("s"), 0.3, top=1))
    c.label((3.6, 0.45), r"\mathrm{a_{1g}}", pos="center")
    v = (28, 20, 1.6, (9.9, 3.2))
    paint(edges(c, v) + sticks(c, v, metal=False) + balls(c, v, r=0.1) + s_cloud(c, v, (0, 0, 0), 0.5, 1, "", up=0))
    c.label((9.9, 0.45), r"\mathrm{s}", pos="center")
    tie(c, (4.2, 0.45), (9.4, 0.45))
    c.text((6.75, 0.8), "same row", size="small", color="mutedtext")
