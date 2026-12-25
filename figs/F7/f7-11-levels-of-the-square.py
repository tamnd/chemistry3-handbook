"""F7, Chapter 11, fig:oct-square-levels. The four rows of the square with their strengths."""

from _f7_11 import FLAT4, NAME, TURN, WARM, WARM_EDGE, balls, d_cloud, page, paint, side, small_row, square, sticks, strength

from chb.figlib import FULL, figure

ROW = (("x2", "B1g"), ("z2", "A1g"), ("xy", "B2g"), ("xz", "Eg"), ("yz", "Eg"))


@figure("f7-11-levels-of-the-square", size=(FULL, 2.75), kind="orbital",
        alt="Five pictures of a metal atom with four ligands in a flat square and one d orbital. x squared minus y squared has the row b1g, z squared a1g, xy b2g, and xz with yz the row eg. The strengths from the front are 3, 1, 0, 0 and 0. The strengths from the side are 0, 0, 4, 2 and 2.")
def four(c):
    page(c, FULL, 2.75)
    for k, (n, r) in enumerate(ROW):
        x = 3.2 + 2.18 * k
        v = (28, 24, 0.82, (x, 4.5))
        paint(sticks(c, v, FLAT4, metal=False) + balls(c, v, FLAT4, r=0.12) + d_cloud(c, v, n, 0.86, size=None))
        c.label((x, 6.55), small_row(r), pos="center")
        c.label((x, 2.85), NAME[n], pos="center", size="small")
        for y, s, color, fill in ((1.75, strength(n, FLAT4), WARM_EDGE, WARM), (0.7, side(n, FLAT4), TURN, "#BFDBFE")):
            s = round(s, 5)
            if s:
                square(c, (x - 0.55, y - 0.32), (x - 0.55 + 0.32 * s, y + 0.32), color=color, fill=fill, width=0.9)
            c.text((x - 0.4 + 0.32 * s, y), f"{s:.0f}", pos="right", gap=0)
    c.text((0.2, 1.75), "front", pos="right", gap=0, size="small", color=WARM_EDGE)
    c.text((0.2, 0.7), "side", pos="right", gap=0, size="small", color=TURN)
    c.path([(9.0, 6.2), (9.0, 6.08), (12.7, 6.08), (12.7, 6.2)], color="muted", width=0.8)
