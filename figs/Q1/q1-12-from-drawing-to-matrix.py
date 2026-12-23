"""Q1, Chapter 12, fig:huc-from-drawing-to-matrix. A ring of five with a tail: drawing, numbers, table."""

from _q1_12 import FULL, PLUS, corners, lines, matrix, numbers, page, radius, ring, sticks, table, tint, BACK

from chb.figlib import figure

BONDS = ring(5) + [(0, 5)]


@figure("q1-12-from-drawing-to-matrix", size=(FULL, 2.4), kind="drawing",
        alt="Left, a drawing of a ring of five carbon atoms with a sixth one above it, with three double bonds. Middle, the same drawing with single lines and the "
            "numbers 1 to 6. Right, the table with six rows and six columns. The line between atoms 3 and 4 is marked, and so are its two ones.")
def way(c):
    page(c, FULL, 2.4)
    s = 1.25
    r = s * radius(5)
    for k, x in enumerate((1.95, 6.1)):
        p = corners(5, r, (x, 2.55), 90)
        p.append((p[0][0], p[0][1] + s))
        if k == 0:
            sticks(c, p, BONDS, [(0, 5), (1, 2), (3, 4)], inside=(x, 2.55), gap=0.16, width=1.5)
        else:
            sticks(c, p, BONDS, width=1.5)
            c.segment(p[2], p[3], color=tint(PLUS, 0.6), width=9, layer=BACK)
            numbers(c, p)
    c.arrow((3.55, 2.75), (4.45, 2.75), color="muted")
    c.arrow((7.65, 2.75), (8.55, 2.75), color="muted")
    a = matrix(6, BONDS)
    assert a.sum() == 12 and a[2, 3] == a[3, 2] == 1
    table(c, 9.45, 4.55, a, cell=0.56)
    for i, j in ((2, 3), (3, 2)):
        px, py = 9.45 + 0.56 * j, 4.55 - 0.56 * (i + 1)
        c.polygon([(px, py), (px + 0.56, py), (px + 0.56, py + 0.56), (px, py + 0.56)], color=PLUS, width=1.8)
    for x, words in ((1.95, "the drawing"), (6.1, "the numbers"), (11.13, "the table")):
        lines(c, x, 0.55, words)
