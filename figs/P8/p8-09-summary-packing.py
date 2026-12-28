"""P8, Chapter 9: the chapter as one ruler."""

from _p8_09 import EDGE, FULL, HEAD, LAND, bilayer, capsule, cut, figure, page, rect, ring, words

X0, X1, Y = 0.45, 13.0, 2.75
END = 1.3


def at(p):
    return X0 + (X1 - X0) * p / END


@figure("p8-09-summary-packing", size=(FULL, 2.9), kind="drawing",
        alt="A line for the packing number from 0 to 1.3 with marks at a third, a half and one. Above it stand a ball, a rod, a sheet that closes to a "
            "bag, and the words water inside. Below it an arrow points to the right, with what pushes that way: salt between charged heads, less water, "
            "and a second tail.")
def ruler(c):
    page(c, FULL, 2.9)
    for a, b, k in ((0, 1 / 3, "liquid"), (1 / 3, 0.5, "rods"), (0.5, 1, "sheets"), (1, END, "between")):
        rect(c, at(a), Y, at(b), Y + 0.35, "ink", 0.8, LAND[k])
    for p, t in ((0, "0"), (1 / 3, "1/3"), (0.5, "1/2"), (1, "1")):
        c.segment((at(p), Y - 0.12), (at(p), Y), width=0.9)
        words(c, at(p), Y - 0.38, t)
    words(c, at(0.75), Y - 0.38, "$p = v/(a\\,l)$")
    cut(c, (at(1 / 6), 5.05), 15, length=0.8, r=0.12, core=0.06)
    capsule(c, (at(5 / 12), 5.05), 0.72, 7, caps=5, tall=0.42, r=0.095, angle=90)
    bilayer(c, at(0.53), at(0.71), 5.05, 9, tall=0.62, r=0.1)
    ring(c, (at(0.87), 5.05), 1.28, 40, tall=0.36, size=0.085)
    for p, t in ((1 / 6, "balls"), (5 / 12, "rods"), (0.62, "sheets"), (0.87, "bags"), (1.15, "water inside")):
        words(c, at(p), 3.45, t)
    words(c, at(1.15), 5.05, ["the crowd", "turns", "inside out"], colour="mutedtext")
    c.arrow((0.45, 1.8), (13.0, 1.8), color=HEAD, width=2.0)
    for x, a, b in ((0.45, "salt between charged heads", "$a$ falls"), (6.35, "less water", "$a$ falls"), (9.3, "a second tail", "$v$ doubles")):
        words(c, x, 1.42, a, pos="right", gap=0)
        words(c, x, 0.98, b, pos="right", colour="mutedtext", gap=0)
    words(c, 13.0, 0.33, "a longer tail pushes nowhere: $v/l$ stays", pos="left", colour=EDGE, gap=0)
