"""P7, Chapter 8, fig:wal-wall-is-a-capacitor. Two salt waters with a wall between them, and the two plates of a capacitor."""

from _p7 import METAL, STRUT, page, plate
from _p7_08 import chloride, potassium, wall, water

from chb.figlib import FULL, figure

HEIGHTS = (1.75, 2.5, 3.25, 4.0, 4.75)


@figure("p7-08-wall-is-a-capacitor", size=(FULL, 2.4), kind="drawing",
        alt="Left: salt water inside, a fatty wall, salt water outside. Five minus charges sit at the inner face of the wall and five plus charges at the "
            "outer face. Right: a capacitor, two metal plates with a gap, with five minus charges on one plate and five plus charges on the other.")
def capacitor(c):
    page(c, FULL, 2.4)
    low, high = 1.3, 5.2
    a, b = 3.0, 3.45
    water(c, 0.4, low, a, high)
    water(c, b, low, 6.05, high)
    wall(c, a, low, b, high)
    for y in HEIGHTS:
        chloride(c, a - 0.22, y)
        potassium(c, b + 0.22, y)
    c.text((1.55, 3.5), STRUT + "salt water")
    c.text((1.55, 3.0), STRUT + "inside")
    c.text((4.9, 3.5), STRUT + "salt water")
    c.text((4.9, 3.0), STRUT + "outside")
    c.text(((a + b) / 2, high), STRUT + "wall", pos="above", gap=1)
    c.text((6.95, 3.25), STRUT + "is like", color="mutedtext")
    p, q = 10.1, 10.55
    plate(c, p - 0.45, low, p, high)
    plate(c, q, low, q + 0.45, high)
    for y in HEIGHTS:
        chloride(c, p - 0.22, y)
        potassium(c, q + 0.22, y)
    for x0, x1 in ((7.95, p - 0.45), (q + 0.45, 12.7)):
        c.segment((x0, 3.25), (x1, 3.25), color=METAL, width=1.2)
    c.text((8.75, 3.35), STRUT + "wire", pos="above", gap=1)
    c.text((11.9, 3.35), STRUT + "wire", pos="above", gap=1)
    c.text(((p + q) / 2, high), STRUT + "gap", pos="above", gap=1)
    c.text((3.2, 0.7), STRUT + "minus and plus stop at the faces")
    c.text(((p + q) / 2, 0.7), STRUT + "two plates")
