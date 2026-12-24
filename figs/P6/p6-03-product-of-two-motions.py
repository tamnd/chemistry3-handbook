"""P6, Chapter 3, fig:prt-rectangle. The factors of two motions as a rectangle of fields."""

from _p6_03 import FACTOR, FULL, SMALL, page, rect, words

from chb.figlib import figure


@figure("p6-03-product-of-two-motions", size=(FULL, 2.9), kind="drawing",
        alt="A rectangle that is cut into four columns and three rows. The widths of the columns are 1, 0.6, 0.36 "
            "and 0.22, the heights of the rows 1, 0.4 and 0.16. The area of a field is the product of the two. All "
            "fields together have the width of one sum and the height of the other.")
def f(c):
    page(c, FULL, 2.9)
    across, up = [0.6**i for i in range(4)], [0.4**j for j in range(3)]
    sx, sy, x0, y0 = 3.3, 2.9, 2.9, 1.3
    x = x0
    for i, a in enumerate(across):
        y = y0
        for j, b in enumerate(up):
            rect(c, x, y, x + a * sx, y + b * sy, color=FACTOR, fill=FACTOR, k=1 - 0.55 * a * b - 0.05, width=0.7)
            if (i, j) in ((0, 0), (1, 0), (0, 1), (1, 1)):
                words(c, x + a * sx / 2, y + b * sy / 2, f"{a * b:.2f}".rstrip("0").rstrip("."), size=SMALL)
            y += b * sy
        words(c, x + a * sx / 2, y0 - 0.28, str(i), size=SMALL)
        x += a * sx
    y = y0
    for j, b in enumerate(up):
        words(c, x0 - 0.2, y + b * sy / 2, str(j), pos="left", size=SMALL)
        y += b * sy
    words(c, (x0 + x) / 2, 0.5, "levels of the first motion: the width is $q_1$")
    words(c, 2.2, y0 + 2.6, "levels of", pos="left")
    words(c, 2.2, y0 + 2.1, "the second:", pos="left")
    words(c, 2.2, y0 + 1.6, "height $q_2$", pos="left")
    words(c, x + 0.25, (y0 + y) / 2 + 0.25, "area", pos="right", color=FACTOR)
    words(c, x + 0.25, (y0 + y) / 2 - 0.25, "$q_1\\,q_2$", pos="right", color=FACTOR)
