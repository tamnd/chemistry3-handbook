"""P6, Chapter 10, fig:vir-rods. One way of two rods on ten places, and the table of all pairs."""

from _p6_10 import ENERGY, FULL, GREY, MANY, MARK, SMALL, WAY, page, rect, words

from chb.figlib import figure


@figure("p6-10-balls-in-one-dimension", size=(FULL, 3.0), kind="drawing",
        alt="On the left a line of ten numbered places. A blue rod covers the places 3 and 4, and a red one covers 7 and 8. "
            "On the right a table with nine columns for the left end of the blue rod and nine rows for the left end of the "
            "red rod. Twenty-five fields along the diagonal are shaded and crossed, and the other fifty-six are empty. The "
            "field 3, 7 has a dot.")
def fig(c):
    page(c, FULL, 3.0)
    x0, a = 0.3, 0.5
    for i in range(10):
        rect(c, x0 + a * i, 3.4, x0 + a * (i + 1), 3.4 + a, color=GREY, width=0.6)
        words(c, x0 + a * (i + 0.5), 3.1, str(i + 1), size=SMALL, tick=True)
    for i, color, k in ((3, WAY, 0.35), (7, ENERGY, 0.6)):
        rect(c, x0 + a * (i - 1) + 0.05, 3.48, x0 + a * (i + 1) - 0.05, 3.88, color=color, fill=color, k=k, width=1.1)
    words(c, x0 + 3 * a, 4.3, "blue rod", color=WAY)
    words(c, x0 + 7 * a, 4.3, "red rod", color=ENERGY)
    words(c, 3.3, 5.6, "one of the ways")
    words(c, 3.3, 2.2, "left ends on 3 and 7", size=SMALL, color=GREY)
    u0, v0, h, lost = 8.1, 1.15, 0.56, 0
    for i in range(1, 10):
        words(c, u0 + h * (i - 0.5), v0 - 0.25, str(i), size=SMALL, tick=True)
        words(c, u0 - 0.22, v0 + h * (i - 0.5), str(i), size=SMALL, tick=True)
        for j in range(1, 10):
            x, y, over = u0 + h * (i - 1), v0 + h * (j - 1), abs(i - j) < 2
            lost += over
            rect(c, x, y, x + h, y + h, color=GREY, fill=GREY if over else None, k=0.7, width=0.6)
            if over:
                c.segment((x + 0.13, y + 0.13), (x + h - 0.13, y + h - 0.13), width=0.8)
                c.segment((x + 0.13, y + h - 0.13), (x + h - 0.13, y + 0.13), width=0.8)
    assert (lost, 81 - lost) == (25, 56)
    c.circle((u0 + 2.5 * h, v0 + 6.5 * h), 0.11, color=MANY, fill=MANY, layer=MARK)
    words(c, u0 + 4.5 * h, 0.4, "left end of the blue rod", color=WAY)
    words(c, u0 + 4.5 * h, 6.6, "all 81 pairs: 25 crossed, 56 left")
    words(c, u0 - 0.65, v0 + 4.5 * h, "left end of", pos="left", color=ENERGY)
    words(c, u0 - 0.65, v0 + 4.5 * h - 0.45, "the red rod", pos="left", color=ENERGY)
