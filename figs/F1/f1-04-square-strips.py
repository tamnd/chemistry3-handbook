"""F1, Chapter 4, fig:slo-square-strips. A square sheet grows on two sides: two strips and one corner."""

from _f1_04 import OTHER, SLOPE, SUGAR

from chb.figlib import WIDE, figure, tint

X, D = 3.0, 0.6                                        # the side and its growth, in the units of the drawing
assert abs((X + D) ** 2 - X ** 2 - (2 * X * D + D ** 2)) < 1e-12


@figure("f1-04-square-strips", size=(WIDE, 2.1), kind="drawing",
        alt="A square with the side x. On its right side and on its upper side lies a strip with the length x and the "
            "width delta x. Where the two strips meet there is a small square with the side delta x.")
def square_strips(c):
    def box(x0, y0, x1, y1, colour, k):
        c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, fill=tint(colour, k), color="ink", width=0.8)
    box(0, 0, X, X, SUGAR, 0.75)
    box(X, 0, X + D, X, OTHER, 0.6)
    box(0, X, X, X + D, OTHER, 0.6)
    box(X, X, X + D, X + D, SLOPE, 0.3)
    c.label((X / 2, X / 2), "x^2", pos="center")
    c.label((X / 2, X + D / 2), r"x\,\Delta x", pos="center")
    c.label((X / 2, 0), "x", pos="below")
    c.label((X + D / 2, 0), r"\Delta x", pos="below")
    c.label((0, X / 2), "x", pos="left")
    c.label((0, X + D / 2), r"\Delta x", pos="left")
    for y, words, colour, to in ((3.3, "the corner", SLOPE, (X + D / 2, X + D / 2)),
                                 (1.75, "two strips", OTHER, (X + D / 2, 1.5))):
        c.segment((X + D + 0.75, y), to, color=colour, width=0.7)
        c.text((X + D + 0.8, y), words, pos="right", color=colour)
    c.label((X + D + 2.2, 3.3), r"(\Delta x)^2", pos="right", color=SLOPE)
    c.label((X + D + 2.2, 1.75), r"2x\,\Delta x", pos="right", color=OTHER)
