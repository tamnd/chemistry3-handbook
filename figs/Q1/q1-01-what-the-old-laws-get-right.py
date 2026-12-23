"""Q1, Chapter 1, fig:col-what-works. The planet picture against nature, in five rows."""

from _q1 import GREY, KINETIC, POTENTIAL, STRUT, page, tint

from chb.figlib import FULL, figure

ROWS = (("two partners, plus and minus, hold each other", "yes", "yes", True),
        ("one nucleus: bound twice as strongly, half as far", "yes", "yes", True),
        ("the atom lasts", "no, 16 ps", "yes", False),
        ("its light has sharp lines", "no, all colours", "yes", False),
        ("all atoms of hydrogen are alike", "no, any size", "yes", False))


@figure("q1-01-what-the-old-laws-get-right", size=(FULL, 2.2), kind="drawing", aspect="auto",
        alt="A table with five rows. The planet picture agrees with nature in two of them: two partners hold each other, and at one "
            "nucleus an electron that is bound twice as strongly is half as far away. It fails in three: that the atom lasts, that its light has sharp lines, and that "
            "all atoms of hydrogen are alike.")
def works(c):
    page(c, FULL, 2.2)
    h, top = 0.86, 4.55
    c.text((8.9, 5.1), STRUT + "planet picture", pos="center")
    c.text((12.1, 5.1), STRUT + "nature", pos="center")
    for k, (what, old, new, good) in enumerate(ROWS):
        y = top - h * k
        colour = POTENTIAL if good else KINETIC
        c.polygon([(7.25, y - h), (10.65, y - h), (10.65, y), (7.25, y)], fill=tint(colour, 0.85), color=None)
        c.segment((0.1, y), (13.35, y), color=tint(GREY, 0.5), width=0.6)
        c.text((0.2, y - h / 2), STRUT + what, pos="right", gap=0)
        c.text((8.95, y - h / 2), STRUT + old, pos="center", color=colour)
        c.text((12.1, y - h / 2), STRUT + new, pos="center")
    c.segment((0.1, top - 5 * h), (13.35, top - 5 * h), color=tint(GREY, 0.5), width=0.6)
