"""F1, Chapter 1, fig:uni-million-cubes. A row, a floor and a box of small cubes: 100, 10,000 and 1,000,000 cm³."""

from _f1_01 import NUMBER, UNIT, WHOLE

from chb.figlib import FULL, figure, tint

assert 100 ** 3 == 10 ** 6


def block(c, x, y, w, h, d, colour):
    """A box of w by h, with the depth d drawn to the upper right."""
    e = 0.55 * d
    line = {"color": colour, "width": 0.8}
    c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill=tint(colour, 0.85), **line)
    c.polygon([(x, y + h), (x + w, y + h), (x + w + e, y + h + e), (x + e, y + h + e)], fill=tint(colour, 0.93), **line)
    c.polygon([(x + w, y), (x + w + e, y + e), (x + w + e, y + h + e), (x + w, y + h)], fill=tint(colour, 0.65), **line)
    for i in range(1, 10):
        c.segment((x + w * i / 10, y), (x + w * i / 10, y + min(h, 0.12)), color=colour, width=0.7)


@figure("f1-01-million-cubes", size=(FULL, 2.3), kind="drawing",
        alt="Three drawings of boxes one metre long. A thin rod is a row of 100 cubes of one centimetre. A flat plate is a floor of 100 rows, "
            "10,000 cubes. A full cube is 100 floors, one million cubes. Marks on the front edges stand every ten centimetres.")
def million_cubes(c):
    c.fixed = 1.0
    for x, h, d, colour, name, count in ((0.1, 0.06, 0.06, UNIT, "a row", "100 cm³"), (4.5, 0.06, 2.6, NUMBER, "a floor", "10,000 cm³"),
                                         (9.4, 2.6, 2.6, WHOLE, "a box", "1,000,000 cm³")):
        block(c, x, 1.0, 2.6, h, d, colour)
        c.text((x + 1.3, 0.55), name, pos="center", color=colour)
        c.text((x + 1.3, 0.05), count, pos="center", color=colour)
    c.segment((0.1, 1.75), (2.7, 1.75), color="muted", width=0.8)
    for x in (0.1, 2.7):
        c.segment((x, 1.65), (x, 1.85), color="muted", width=0.8)
    c.text((1.4, 2.1), "1 m", pos="center")
    c.arrow((3.1, 1.2), (4.1, 1.2), color="muted", width=1.2)
    c.text((3.6, 1.6), r"$\times 100$", pos="center")
    c.arrow((8.0, 1.2), (9.0, 1.2), color="muted", width=1.2)
    c.text((8.5, 0.75), r"$\times 100$", pos="center")
