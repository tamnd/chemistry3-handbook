"""S2, Chapter 8, fig:six-six-and-not-six. Paper stars with four, five, six and eight arms."""

from _s2 import cards, page
from _s2_08 import LONG, flake, pointed

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-08-six-and-not-six", size=(FULL, 3.4), kind="drawing",
        alt="Six paper stars on cards. A: yellow, five points. B: blue, six arms with branches. C: green, eight arms with branches. D: red, "
            "four points. E: purple, six points. F: orange, five arms with branches.")
def six_and_not_six(c):
    page(c, FULL, 3.4)
    p = [d.sub((0, 1.22), 1.12) for d in cards(c, 3.4, "ABCDEF", per=3)]
    pointed(p[0], 5, 1.12)
    flake(p[1], LONG, 6, fill="#5B8FCB", edge="#2C4A78")
    flake(p[2], [(0.0, 0.62, 0.13, 0.0), (0.62, 0.8, 0.13, 0.24), (0.8, 1.15, 0.12, 0.0)], 8, fill="#57A86B", edge="#22563A")
    pointed(p[3], 4, 1.15, fill="#E4483C", edge="#8E241C")
    pointed(p[4], 6, 1.12, deep=0.52, fill="#9C7BD0", edge="#4B3A86")
    flake(p[5], LONG, 5, fill="#F09A3E", edge="#8A4E12")
