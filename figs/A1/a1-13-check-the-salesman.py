"""A1, Chapter 13, fig:ubg-check-salesman. Four sources of a method for nitrate in soil, as squares."""

from _a1_13 import END, GLASS, IODINE, REPEATS, STRUT, W, bar, page, square
from chb.figlib import FULL, figure

H, K = 2.0, 1.1
ALL = (("the bags of soil", 3.0, IODINE), ("the thinning", 0.5, GLASS), ("the line", 1.0, END), ("the repeats", 1.0, REPEATS))


@figure("a1-13-check-the-salesman", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Four bars and the same four as squares: the bags of soil 3.0 percent, the thinning 0.5, the line 1.0 and the repeats 1.0.")
def soil(c):
    page(c, FULL, H)
    for k, (name, u, colour) in enumerate(ALL):
        bar(c, 3.0, 4.1 - 0.95 * k, K * u, colour, 0.46, f"{u:.1f}", name)
    c.text((3.0, 0.45), STRUT + "in percent", pos="right", color="mutedtext")
    x = 7.75
    for _, u, colour in ALL:
        square(c, x, 0.95, K * u, colour)
        x += K * u + 0.2
    assert x < W + 0.2
