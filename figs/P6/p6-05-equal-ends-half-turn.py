"""P6, Chapter 5, fig:stp-half-turn. Half a turn of CO and of nitrogen."""

from _p6_05 import ENERGY, FULL, GREY, MANY, SMALL, WAY, page, spin_arrow, two_atoms, words

from chb.figlib import figure


@figure("p6-05-equal-ends-half-turn", size=(FULL, 2.7), kind="drawing",
        alt="Two rows with three pictures: before, on the way, after half a turn. In the upper row the carbon is left and the "
            "oxygen right with a ring; after the turn the oxygen with the ring is left: a new position. In the lower row two "
            "nitrogen atoms lie side by side before and after; only the ring has changed sides: the same position.")
def f(c):
    page(c, FULL, 2.7)
    for x, s in ((2.7, "before"), (6.0, "on the way"), (9.0, "after")):
        words(c, x, 6.4, s)
    for y, a, b, end, color in ((4.6, "C", "O", "new", WAY), (1.75, "N", "N", "the same", ENERGY)):
        words(c, 0.75, y, a + b if a != b else r"N$_2$")
        two_atoms(c, 2.7, y, a, b, turn=0, r=0.36, ring=True)
        two_atoms(c, 6.0, y, a, b, turn=65, r=0.36, ring=True)
        spin_arrow(c, 6.0, y, 1.15, 5, 48, color=MANY, width=1.4)
        spin_arrow(c, 6.0, y, 1.15, 185, 228, color=MANY, width=1.4)
        two_atoms(c, 9.0, y, a, b, turn=180, r=0.36, ring=True)
        words(c, 11.9, y + 0.22, end, color=color)
        words(c, 11.9, y - 0.22, "position", color=color)
    c.segment((0.4, 3.17), (13.1, 3.17), color=GREY, width=0.4)
    words(c, 6.0, 0.28, "The ring marks one end for you. The atoms have no such mark.", size=SMALL, color=GREY)
