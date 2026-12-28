"""T4, Chapter 6, Section 2. The line with its three steps."""

from _t4_06 import ENERGY, FULL, GONE, MASS, arrow, figure, page, says, stream, unit, words

H = 2.5


@figure("t4-06-three-steps", size=(FULL, H), kind="apparatus",
        alt="A flow sheet with three boxes in a row: burn, turn on the catalyst, take up in acid. Sulfur and air go into the first box. Sulfur dioxide goes to the second and sulfur trioxide to the third. Water goes into the third box and acid comes out of it. A gas that is nearly clean leaves for good. From the three boxes come 297, 99 and 132 kilojoules of heat for one mole of sulfur.")
def way(c):
    page(c, FULL, H)
    y = 3.4
    a = unit(c, 2.6, y, ["burn", "the sulfur"], w=2.2, h=1.3)
    b = unit(c, 6.6, y, ["turn on", "the catalyst"], w=2.2, h=1.3)
    d = unit(c, 10.6, y, ["take up", "in strong acid"], w=2.5, h=1.3)
    stream(c, (0.3, y), a, says_="sulfur")
    stream(c, (2.6, 5.4), a)
    words(c, 2.6, 5.7, "air", colour=MASS)
    stream(c, a, b, says_="SO₂")
    stream(c, b, d, says_="SO₃")
    stream(c, (10.1, 5.4), (10.1, y + 0.65))
    words(c, 9.9, 5.75, "water", colour=MASS)
    arrow(c, [(11.2, y + 0.65), (11.2, 5.4)], "gone")
    words(c, 11.75, 5.75, "nearly clean gas", colour=GONE)
    stream(c, d, (13.2, y), says_="acid")
    for x, much in ((2.6, 297), (6.6, 99), (10.6, 132)):
        arrow(c, [(x, y - 0.65), (x, 1.35)], "energy")
        words(c, x, 1.0, f"{much} kJ", colour=ENERGY)
    says(c, 13.3, 0.4, "computed for one mole of sulfur")
