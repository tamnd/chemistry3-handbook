"""P6, Chapter 4, fig:mon-lab-grid. The grid of the lab with the first throw."""

from _p6_04 import FULL, GREY, SMALL, WAY, disc, page, rect, words

from chb.figlib import figure


@figure("p6-04-lab-grid-of-beads", size=(FULL, 2.8), kind="drawing",
        alt="A square of ten rows and ten columns with the digits 0 to 9 along the left side and the upper side. Dots stand in "
            "row 4 and column 1, in row 0 and column 7, and in row 7 and column 0. Beside it an example: 41 means row 4, "
            "column 1.")
def f(c):
    page(c, FULL, 2.8)
    x0, y1, a = 1.7, 6.0, 0.555
    for i in range(10):
        words(c, x0 - 0.25, y1 - a * (i + 0.5), str(i), pos="left", size=SMALL, color=GREY)
        words(c, x0 + a * (i + 0.5), y1 + 0.25, str(i), size=SMALL, color=GREY)
        for j in range(10):
            rect(c, x0 + a * j, y1 - a * (i + 1), x0 + a * (j + 1), y1 - a * i, width=0.6)
    words(c, x0 + 5 * a, 6.72, "second digit: column", size=SMALL)
    words(c, 0.2, 6.72, "first digit: row", size=SMALL, pos="right")
    for row, col in ((4, 1), (0, 7), (7, 0)):
        disc(c, x0 + a * (col + 0.5), y1 - a * (row + 0.5), r=0.17)
    words(c, 8.2, 5.2, "first throw of three:", pos="right")
    for i, (s, t) in enumerate((("41", "row 4, column 1"), ("07", "row 0, column 7"), ("70", "row 7, column 0"))):
        y = 4.3 - 0.85 * i
        rect(c, 8.2, y - 0.3, 9.1, y + 0.3, color=WAY, fill=WAY, k=0.88)
        words(c, 8.65, y, s)
        words(c, 9.35, y, t, pos="right")
    words(c, 8.2, 1.5, "Three boxes, no box twice.", pos="right", size=SMALL, color=GREY)
