"""T4, Chapter 1, Section 1. Where 100 tons of coal went in a gasworks (gardner1915, page 47)."""

import math

from _t4_01 import FILL, FULL, GREY, TAR, WATER, figure, flame, lamp, page, rect, says, tint, words

COLOURS = "real"
H = 2.95
OUT = [("gas", 22.25, "#E3B341"), ("ammonia water", 9.5, WATER), ("tar", 8.5, TAR), ("coke", 59.75, "#6B6F76")]
assert sum(m for _, m, _ in OUT) == 100
K = 0.047                                    # centimetres for one ton


def band(c, a, b, w, colour):
    """A stream of the width w from the point a to the point b, both on its lower side."""
    n = 30
    low = [(a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * (1 - math.cos(math.pi * k / n)) / 2) for k in range(n + 1)]
    c.path(low + [(x, y + w) for x, y in reversed(low)], closed=True, color=None, width=0, fill=colour, layer=FILL)


@figure("t4-01-gasworks", size=(FULL, H), kind="drawing",
        alt="A stream of 100 tons of coal goes into a retort over a fire and parts into four streams whose width shows their mass: gas 22.25 tons to a street lamp, ammonia water 9.5, tar 8.5 and coke 59.75.")
def way(c):
    page(c, FULL, H)
    low = 1.5
    rect(c, 0.3, low, 2.0, low + 100 * K, colour="ink", width=0.9, fill="#3A3D42")
    words(c, 1.15, low + 50 * K, ["100 tons", "of coal"], colour="white")
    rect(c, 2.0, low - 0.1, 4.6, low + 100 * K + 0.1, width=1.4, fill=tint(GREY, 0.75))
    words(c, 3.3, low + 50 * K, ["retort:", "hot, and", "without air"])
    for k in range(4):
        flame(c, 2.4 + 0.6 * k, 0.55, 0.42)
    y0 = low + 100 * K
    tops = [7.05, 5.5, 4.55, 3.6]
    for (name, m, colour), top in zip(OUT, tops):
        y0 -= m * K
        band(c, (4.6, y0), (9.1, top - m * K), m * K, colour)
        y = top - m * K / 2
        words(c, 9.35, y, f"{name}, {m:g} tons", pos="right")
    lamp(c, 12.75, 5.7, 1.5)
    says(c, 13.2, 0.35, "measured: mean values of five works")
