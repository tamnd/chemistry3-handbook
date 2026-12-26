"""P6, Chapter 6, fig:oph-summary. From the signs of the spins to the heat of two gases."""

from _p6_06 import ENERGY, EVEN, FULL, GREY, ODD, SMALL, STORE, arrow, card, h2, page, words

from chb.figlib import figure


@figure("p6-06-summary-two-kinds", size=(FULL, 3.2), kind="drawing",
        alt="Four columns with arrows from left to right. Spins opposed, one state: even J: a quarter in the warm: comes to rest on J = 0. "
            "Spins alike, three states: odd J: three quarters: stays on J = 1. An arrow down between the kinds in the cold: 1419 "
            "joules a mole, slow alone, fast at a surface with unpaired electrons.")
def f(c):
    page(c, FULL, 3.2)
    for x, s in ((1.7, "spins"), (5.0, "turns"), (8.2, "in the warm"), (11.5, "in the cold")):
        words(c, x, 7.65, s, color=STORE)
    c.segment((0.3, 7.3), (13.1, 7.3), color=STORE, width=0.8)
    for y, ortho, color, name, a, b, d, e in (
            (5.75, True, ODD, "ortho", ["three states"], ["odd $J$", "1, 3, 5"], ["three", "quarters"], ["stays on", "$J=1$"]),
            (2.35, False, EVEN, "para", ["one state"], ["even $J$", "0, 2, 4"], ["one", "quarter"], ["rests on", "$J=0$"])):
        h2(c, 1.7, y + 0.25, ortho, r=0.38)
        words(c, 1.7, y - 0.55, name + ": " + a[0], size=SMALL, color=color)
        for x, rows in ((5.0, b), (8.2, d), (11.5, e)):
            card(c, x - 1.1, y - 0.6, x + 1.1, y + 0.6, rows, color=color)
        for x in (3.0, 6.2, 9.4):
            arrow(c, (x, y), (x + 0.8, y), color=STORE, width=1.4)
    arrow(c, (11.5, 5.0), (11.5, 3.1), color=ENERGY, width=2.0)
    words(c, 11.25, 4.3, "1419 J/mol out", pos="left", size=SMALL, color=ENERGY)
    words(c, 11.25, 3.85, "slow, or fast at a surface", pos="left", size=SMALL, color=GREY)
    words(c, 6.7, 0.75, "Half a turn exchanges the two protons, and the whole must change its sign.", size=SMALL, color=STORE)
