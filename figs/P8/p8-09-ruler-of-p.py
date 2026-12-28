"""P8, Chapter 9: the packing number as a ruler, and the head area of a tail with twelve carbons on the same line."""

from _p8_09 import FULL, HEAD, L, LAND, V, bilayer, capsule, cut, figure, packing, page, rect, says, shape, words

X0, X1, Y = 0.9, 12.7, 2.35


def at(p):
    return X0 + (X1 - X0) * (p - 0.15) / 1.05


assert [shape(p) for p in (0.3, 0.4, 0.7, 1.1)] == ["ball", "rod", "sheet", "inside out"]
assert abs(packing(V / L / 0.5) - 0.5) < 1e-12


@figure("p8-09-ruler-of-p", size=(FULL, 2.85), kind="graph",
        alt="A line for the packing number p from 0.2 to 1.2. Up to a third stands a ball, from a third to a half a rod, from a half to one "
            "a sheet, and beyond one the words water inside. Below the line stand the head areas of a tail with twelve carbons: 0.63 "
            "square nanometres at a third, 0.42 at a half and 0.21 at one. Marks show 0.60 at 0.35 and 0.50 at 0.42.")
def ruler(c):
    page(c, FULL, 2.85)
    for a, b, k, t in ((0.15, 1 / 3, "liquid", "ball"), (1 / 3, 0.5, "rods", "rod"), (0.5, 1, "sheets", "sheet"), (1, 1.2, "between", "water inside")):
        rect(c, at(a), Y, at(b), Y + 0.62, "ink", 0.8, LAND[k])
        words(c, (at(a) + at(b)) / 2, Y + 0.31, t)
    for p in (0.2, 1 / 3, 0.5, 1, 1.2):
        c.segment((at(p), Y - 0.1), (at(p), Y), width=0.9)
    for p, t in ((0.2, "0.2"), (1 / 3, "1/3"), (0.5, "1/2"), (1, "1"), (1.2, "1.2")):
        words(c, at(p), Y - 0.35, t)
    words(c, at(0.75), Y - 0.35, "packing number $p$", colour="mutedtext")
    for p in (1 / 3, 0.5, 1):
        a = V / L / p
        c.segment((at(p), 1.72), (at(p), 1.42), width=0.9, dash="dotted")
        words(c, at(p), 1.15, f"{a:.2f}")
    words(c, at(0.75), 1.15, "area $a$ of the head, nm²", colour="mutedtext")
    for a, t in ((0.60, "0.60"), (0.50, "0.50")):
        x = at(packing(a))
        c.polygon([(x, Y + 0.64), (x - 0.12, Y + 0.95), (x + 0.12, Y + 0.95)], fill=HEAD, color=HEAD, width=0.5)
    words(c, at(packing(0.60)) + 0.05, Y + 1.25, "0.60", pos="left")
    words(c, at(packing(0.50)) - 0.05, Y + 1.25, "0.50 nm²", pos="right")
    cut(c, (1.75, 5.75), 15, length=0.78, r=0.12, core=0.06)
    capsule(c, (5.35, 5.75), 1.0, 9, tall=0.72, r=0.12)
    bilayer(c, 8.1, 11.6, 5.75, 14, tall=0.72, r=0.12)
    says(c, 13.2, 0.35, "computed for a tail with twelve carbons")
