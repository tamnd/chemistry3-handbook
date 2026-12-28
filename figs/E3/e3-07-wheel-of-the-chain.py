"""E3, Chapter 7, fig:oil-wheel. One turn of the chain: what goes in, what comes out, and the arrows of the single electrons."""

import math

from _e3_07 import FAT, FULL, GREY, INK, OXY, atom, bent, bond, chain, figure, half, math, oil, oxygen, page, spin, words


@figure("e3-07-wheel-of-the-chain", size=(FULL, 3.55), aspect="auto", kind="mechanism",
        alt="Left, a wheel with two stations, a carbon radical and a peroxyl radical. Oxygen goes in above, RH goes in below on the "
            "right and ROOH comes out below on the left. Right, the two steps with half-headed arrows: three for the step with "
            "oxygen and three for the step that takes a hydrogen atom.")
def wheel(c):
    page(c, FULL, 3.55)
    x, y, r = 3.35, 4.6, 1.75
    for a, b in ((155, 27), (-25, -153)):
        c.path([(x + r * math.cos(math.radians(a + (b - a) * k / 40)), y + r * math.sin(math.radians(a + (b - a) * k / 40))) for k in range(41)], color=FAT, width=2.6, arrow="->")
    atom(c, x - r, y, "R")
    spin(c, x - r + 0.24, y)
    atom(c, x + r - 0.1, y, "ROO")
    spin(c, x + r + 0.36, y)
    bent(c, (1.6, 7.85), (x - 0.25, y + r + 0.12), 0.25, OXY)
    atom(c, 1.25, 8.05, "O_2", OXY)
    bent(c, (5.5, 1.5), (x + 0.45, y - r - 0.1), -0.25)
    atom(c, 5.6, 1.2, "RH")
    bent(c, (x - 0.45, y - r - 0.1), (1.35, 1.5), -0.25)
    atom(c, 1.2, 1.2, "ROOH")
    words(c, x, y + 0.95, "fast", color="mutedtext")
    words(c, x, y - 0.95, "slow", color="mutedtext")
    words(c, x, 0.45, "one turn", color="mutedtext")
    c.segment((6.85, 0.6), (6.85, 8.4), color=GREY, width=0.6)
    words(c, 7.2, 8.35, "fast: oxygen joins", pos="right")
    y = 6.75
    atom(c, 7.6, y, "R")
    spin(c, 7.86, y)
    atom(c, 9.2, y, "O")
    atom(c, 10.2, y, "O")
    bond(c, (9.2, y), (10.2, y), 2, 0.22)
    half(c, (7.95, y + 0.12), (8.42, y + 0.1), 0.28)
    half(c, (9.62, y + 0.12), (8.62, y + 0.1), -0.34)
    half(c, (9.78, y - 0.14), (10.22, y - 0.28), -0.2)
    c.arrow((10.75, y), (11.35, y), color=INK)
    atom(c, 12.2, y, "ROO", INK)
    spin(c, 12.67, y)
    words(c, 7.2, 4.9, "slow: it takes the next hydrogen atom", pos="right")
    y = 3.3
    atom(c, 7.75, y, "ROO")
    spin(c, 8.22, y)
    atom(c, 9.4, y, "H")
    atom(c, 10.4, y, "R")
    bond(c, (9.4, y), (10.4, y), 1, 0.22)
    half(c, (8.33, y + 0.12), (8.8, y + 0.1), 0.28)
    half(c, (9.82, y + 0.1), (8.95, y + 0.1), -0.36)
    half(c, (9.95, y - 0.1), (10.4, y - 0.26), -0.2)
    c.arrow((10.8, y), (11.35, y), color=INK)
    atom(c, 12.2, y + 0.3, "ROOH")
    atom(c, 12.05, y - 0.35, "R")
    spin(c, 12.31, y - 0.35)
    words(c, 7.2, 1.6, "R is the rest of an oil chain.", pos="right", color="mutedtext")
    words(c, 7.2, 1.1, "The new R• begins the next turn.", pos="right", color="mutedtext")
