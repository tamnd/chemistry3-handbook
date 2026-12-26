"""O3, Chapter 13: twins that are not equal."""

from _o3_13 import GREY, INK, page, words
from chb.figlib import FULL, figure


@figure("o3-13-twins-that-are-not-equal", size=(FULL, 1.95), aspect="auto", kind="structure",
        alt="Left: an ion with a CH2 group and a CH3 group at a carbon atom that carries OH. A curved arrow shows that the H atom "
            "of OH moves to the CH2 group. Right: the ion of acetone with two CH3 groups at the C=O. One CH3 is marked new and "
            "the other one old. The new one is lost more often.")
def twins_that_are_not_equal(c):
    page(c, FULL, 1.95)
    for x, names in ((3.0, ("CH$_2$", "OH")), (10.0, ("CH$_3$", "O"))):
        c.segment((x, 2.45), (x - 1.1, 1.75), color=INK, width=1.6)
        c.segment((x, 2.45), (x + 1.1, 1.75), color=INK, width=1.6)
        c.segment((x, 2.45), (x, 3.45), color=INK, width=1.6)
        if x < 5:
            c.segment((x - 0.1, 2.58), (x - 1.05, 1.98), color=INK, width=1.6)
        else:
            c.segment((x + 0.14, 2.5), (x + 0.14, 3.45), color=INK, width=1.6)
        words(c, x - 1.5, 1.55, names[0], "#0F6868")
        words(c, x + 1.5, 1.55, "CH$_3$")
        words(c, x + (0.17 if x < 5 else 0.05), 3.75, names[1])
        c.path([(x - 2.2, 4.3), (x - 2.4, 4.3), (x - 2.4, 1.1), (x - 2.2, 1.1)], color=GREY, width=0.9)
        c.path([(x + 2.2, 4.3), (x + 2.4, 4.3), (x + 2.4, 1.1), (x + 2.2, 1.1)], color=GREY, width=0.9)
        words(c, x + 2.62, 4.3, r"$^{+\bullet}$")
    c.path([(2.75, 3.85), (1.9, 3.75), (1.5, 3.0), (1.45, 2.0)], color="#0F6868", width=1.3, smooth=True)
    c.arrow((1.47, 2.4), (1.45, 1.95), color="#0F6868", width=1.3)
    words(c, 1.15, 3.3, "H", "#0F6868")
    c.arrow((6.0, 2.7), (7.1, 2.7), color=INK, width=1.2)
    words(c, 8.5, 0.7, "new: lost more often", "#0F6868")
    words(c, 11.9, 0.7, "old")
