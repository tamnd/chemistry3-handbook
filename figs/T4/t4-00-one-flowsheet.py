"""T4, How to use this book, fig:t4-one-flowsheet. How to read a flow sheet of this volume: an invented plant with every kind of arrow."""

from _t4_00 import ENERGY, FULL, GONE, GREY, LINE, MASS, ROUND, dotted_box, figure, page, stream, unit, words

H = 2.6


@figure("t4-00-one-flowsheet", size=(FULL, H), kind="drawing",
        alt="A flow sheet of a plant that does not exist. Stream 1, the raw material, goes into a box named clean, stream 2 into a box named react, stream 3 into a box named part. Stream 4, the product, leaves on the right. Stream 5 goes from part back to the entrance of react, with a double head. "
            "Stream 6 leaves the way back at the top and ends at a bar: a purge. A wavy red arrow of heat leaves the box react. A dotted orange line runs round the whole plant. Below, the four arrows have their names: mass, energy, goes round again, leaves for good.")
def way(c):
    page(c, FULL, H)
    y = 3.3
    clean, react, part = unit(c, 3.1, y, "clean"), unit(c, 6.6, y, "react", colour=GREY, strong=True), unit(c, 10.1, y, "part")
    stream(c, (0.2, y), clean, n=1)
    stream(c, clean, react, n=2, at=0.35)
    stream(c, react, part, n=3)
    stream(c, part, (13.2, y), n=4, at=0.6)
    words(c, 0.72, y + 0.85, ["raw", "material"], colour=MASS)
    words(c, 12.35, y + 0.65, "product", colour=MASS)
    stream(c, part, (4.95, y), kind="round", n=5, by=((10.1, 5.0), (4.95, 5.0)))
    stream(c, (10.1, 5.0), (12.0, 5.0), kind="gone", n=6, at=0.45)
    words(c, 12.2, 5.0, "purge", pos="right", colour=GONE)
    stream(c, react, (6.6, 1.75), kind="energy")
    words(c, 6.85, 1.85, "heat for a neighbour", pos="right", colour=ENERGY)
    dotted_box(c, 1.55, 2.2, 11.55, 5.6)
    words(c, 1.75, 5.95, "the line of the account", pos="right", colour=LINE)
    x = 0.2
    for kind, say, ink, wide in (("mass", "mass", MASS, 2.55), ("energy", "energy", ENERGY, 2.85), ("round", "goes round again", ROUND, 4.2), ("gone", "leaves for good", GONE, 3.0)):
        stream(c, (x, 0.5), (x + 1.0, 0.5), kind=kind)
        words(c, x + 1.15, 0.5, say, pos="right", colour=ink)
        x += wide
