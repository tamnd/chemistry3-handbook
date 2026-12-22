"""F4, Chapter 3, fig:sal-count-is-not-said. How the 2 of calcium chloride comes back from the charges."""

from _f4_tags import COUNT, MINUS, PLUS, page, tag, tint
from _f4_tiles import rows, smallest

from chb.figlib import FULL, figure


@figure("f4-03-count-is-not-said", size=(FULL, 1.55), aspect="auto", kind="drawing",
        alt="On the left the name calcium chloride, with no number in it. In the middle the ions as tiles: one calcium "
            "with two positive charges over two chlorides with one negative charge each. On the right the formula "
            "CaCl2, with the 2 in a ring. The number comes from the charges.")
def count_is_not_said(c):
    page(c, FULL, 1.55)
    tag(c, 0.2, 2.15, "calcium", 1.75, PLUS)
    tag(c, 2.05, 2.15, "chloride", 1.85, MINUS)
    c.text((2.05, 1.05), "no number here", color="muted")
    c.arrow((4.15, 2.46), (5.25, 2.46), color="muted", width=1.2)
    assert smallest(2, 1) == (1, 2)
    rows(c, 5.6, 1.8, ("Ca", 2), ("Cl", -1), 1, 2, unit=1.15, h=0.65)
    c.text((6.75, 1.05), "one needs two", color="muted")
    c.arrow((8.2, 2.46), (9.3, 2.46), color="muted", width=1.2)
    c.circle((11.77, 2.32), 0.27, fill=tint(COUNT, 0.8), color=COUNT, width=1.2)
    c.label((11.1, 2.46), r"\mathrm{CaCl}", pos="center")
    c.label((11.77, 2.32), "2", pos="center")
    c.text((11.2, 1.05), "the number is back", color=COUNT)
